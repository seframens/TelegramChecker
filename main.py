# Киви библиотека для кроссплатформенных приложений
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
# Библиотека аналогичная регексу на шарпе (у них как оказалось даже синтаксис одинаковый, кроме использования спец. символов)
import re


# Так как разделы имеют схожее строение между собой, то написаны общие методы проверки формата этих групп, на которые можно будет ссылаться в других разделах
# Описывать каждый метод не вижу смысла, потому что друг от друга ничем не отличаются, кроме некоторых нюансов
# match сравнивает строки с шаблоном по написанному паттерну. Паттерн в нашем случае условие, которому группа должна соответствовать
# Символ ^ - строка должна начинаться с n-символа (в checkGroupOne это цифра 1). $ - конец строки
# \d - это digit, то есть цифры (в {} пишется их количество)
def checkGroupOne(group, errors):
    if not re.match(r'^1\d{4}$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

def checkGroupTwo(group, errors):
    # [0-2] промежуток от 0 до 2, потому что во второй группе k имеет только эти допустимые значения
    if not re.match(r'^2\d{3}[0-2]$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

def checkGroupThree(group, errors):
    if not re.match(r'^3\d{4}$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

def checkGroupFour(group, errors):
    if not re.match(r'^4\d{4}$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

# Думаю эта проверка хромает больше всего. Предположение, которое возникло только сейчас из-за моей невнимательности: в файле kn-15 отсутствуют 14 и 15 страницы
def checkGroupFive(group, errors):
    # Может выглядеть непонятно, но я решил по-простому обозначить область допустимых значений
    # Первые скобки от 11 до 91, вторые от 01 до 10
    if not re.match(r'^5(00|11|14|15|2[2-9]|3[5-9]|4[0-8]|5[2-9]|6[0-9]|7([0-4]|[7-9])|8[0-9]|9[0-1])(0[0-9]|10|'
                    r'00|11|14|15|2[2-9]|3[5-9]|4[0-8]|5[2-9]|6[0-9]|7([0-4]|[7-9])|8[0-9]|9[0-1])$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

def checkGroupSix(group, errors):
    if not re.match(r'^6(00|11|14|15|2[2-9]|3[5-9]|4[0-8]|5[2-9]|6[0-9]|7([0-4]|[7-9])|8[0-9]|9[0-1])(0[0-9]|10|'
                    r'00|11|14|15|2[2-9]|3[5-9]|4[0-8]|5[2-9]|6[0-9]|7([0-4]|[7-9])|8[0-9]|9[0-1])$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

def checkGroupSeven(group, errors):
    if not re.match(r'^7\d{3}[0-9]$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

def checkGroupEight(group, errors):
    if not re.match(r'^8[0-5]\d{3}$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

def checkGroupZero(group, errors):
    if not re.match(r'^0\d{3}[0-4]$', group):
        errors.append(f"Неверный формат группы {group}")
        return False
    return True

# Проверка порядка разделов
def isCheckOrderChapter(chapters, errors):
    # Словарь разделов от 1 до 9
    order = {
        '1': 1,  # Раздел 1
        '922': 2,  # Раздел 2
        '933': 3,  # Раздел 3
        '944': 4,  # Раздел 4
        '955': 5,  # Раздел 5
        '966': 6,  # Раздел 6
        '977': 7  # Раздел 7
    }

    # Множество для хранения уже встреченных префиксов разделов
    seen = set()

    isOrdered = True

    # Первое число предыдущего раздела
    orderPrevious = 0

    # Число предыдущего раздела
    previous = ''

    for chapter in chapters:
        if not chapter:
            continue

        currentDigit = chapter[0]

        # Определяем тип раздела
        if currentDigit.startswith('922'):
            chapterId = currentDigit[:5]
            chapterPrefix = '922'
            chapterName = 'Раздел 2'
        elif currentDigit.startswith('933'):
            chapterId = currentDigit[:5]
            chapterPrefix = '933'
            chapterName = 'Раздел 3'
        elif currentDigit.startswith('944'):
            chapterId = currentDigit[:5]
            chapterPrefix = '944'
            chapterName = 'Раздел 4'
        elif currentDigit.startswith('955'):
            chapterId = currentDigit[:5]
            chapterPrefix = '955'
            chapterName = 'Раздел 5'
        elif currentDigit.startswith('966'):
            chapterId = currentDigit[:5]
            chapterPrefix = '966'
            chapterName = 'Раздел 6'
        elif currentDigit.startswith('977'):
            chapterId = currentDigit[:5]
            chapterPrefix = '977'
            chapterName = 'Раздел 7'
        elif currentDigit.startswith('1'):
            chapterId = '1'
            chapterPrefix = '1'
            chapterName = 'Раздел 1'
        else:
            errors.append(f"Неизвестный раздел: {currentDigit}")
            continue

        if chapterId in seen:
            errors.append(f"{chapterName} - {chapterId} не может подаваться дважды за один день")
            continue

        seen.add(chapterId)

        # Получаем значение текущего раздела из словаря
        orderCurrent = order.get(chapterPrefix, 99)

        # Если текущее число начала раздела окажется меньше предыдущего числа начала раздела
        if orderCurrent < orderPrevious:
            errors.append(f"{chapterName} не может идти после {previous}")
            isOrdered = False

        orderPrevious = orderCurrent
        previous = chapterName

    return isOrdered

# Проверка порядка групп внутри разделов
def isCheckOrderGroup(groups, chapterName, errors):
    # Словарь с порядком групп от 1 до 0
    order = {
        '1': 1, # Группа 1
        '2': 2, # Группа 2
        '3': 3, # Группа 3
        '4': 4, # Группа 4
        '5': 5, # Группа 5
        '6': 6, # Группа 6
        '7': 7, # Группа 7
        '8': 8, # Группа 8
        '0': 9 # Группа 0
    }

    isOrdered = True

    # Первое число предыдущей группы
    orderPrevious = 0
    # Число предыдущей группы
    previous = ''
    for group in groups:
        # Текущее первое число в группе
        currentDigit = group[0]
        if currentDigit not in order:
            continue

        # Присваиваем номер текущей группы из словаря
        orderCurrent = order[currentDigit]
        # Если текущее число начала группы окажется меньше предыдущего числа начала группы
        if orderCurrent < orderPrevious:
            errors.append(f"Группы {chapterName} идут не по порядку")
            isOrdered = False
        orderPrevious = orderCurrent
        previous = currentDigit

    return isOrdered

# Проверка неповторяемости групп внутри разделов
def isCheckUqGroup(groups, chapterName, errors):
    # Множество для хранения чисел
    digits = set()

    isUnique = True

    # Сравнивает каждое число с другими числами
    for group in groups:
        # Берём первое число
        currentDigit = group[0]

        # Если такое число уже встречалось, то выводим ошибку
        if currentDigit in digits:
            errors.append(f"{chapterName} - {currentDigit} группа встречается несколько раз")
            isUnique = False
        digits.add(currentDigit)

    return isUnique

# Определяет раздел по его префиксу
def getChapterName(chapterGroups):
    if not chapterGroups:
        return "неизвестного раздела"

    firstGroup = chapterGroups[0]

    if firstGroup.startswith('1'):
        return "раздела 1"
    if firstGroup.startswith('922'):
        return "раздела 2"
    elif firstGroup.startswith('933'):
        return "раздела 3"
    elif firstGroup.startswith('944'):
        return "раздела 4"
    elif firstGroup.startswith('955'):
        return "раздела 5"
    elif firstGroup.startswith('966'):
        return "раздела 6"
    elif firstGroup.startswith('977'):
        return "раздела 7"

    return "неизвестного раздела"

# Проверка сразу двух разделов 1 и 2 из-за одинаковой структуры
def checkChapterOneTwo(groups, errors):
    # Первые цифры групп
    digitFirst = {'1', '2', '3', '4', '5', '6', '7', '8', '0'}

    # Переменная отвечающая, недопустимая ли это группа
    isNotGroup = False

    # Перебор каждой группы из раздела
    # При совпадении цифр будут вызываться методы, описанные выше
    for group in groups:
        if group[0] not in digitFirst:
            errors.append(f"Недопустимая группа {group}")
            isNotGroup = True
            # Не будем сразу завершать метод, если цифра недопустима, пусть проверяются остальные группы в разделе
            continue
        if group[0] == '1':
            checkGroupOne(group, errors)
        elif group[0] == '2':
            checkGroupTwo(group, errors)
        elif group[0] == '3':
            checkGroupThree(group, errors)
        elif group[0] == '4':
            checkGroupFour(group, errors)
        elif group[0] == '5':
            checkGroupFive(group, errors)
        elif group[0] == '6':
            checkGroupSix(group, errors)
        elif group[0] == '7':
            checkGroupSeven(group, errors)
        elif group[0] == '8':
            checkGroupEight(group, errors)
        elif group[0] == '0':
            checkGroupZero(group, errors)

        # Если была недопустимая группа — не проверяем порядок и уникальность
    if isNotGroup:
        return

    isCheckOrderGroup(groups, "раздела 1-2", errors)
    isCheckUqGroup(groups, "Раздел 1-2", errors)

# Раздел 3
def checkChapterThree(groups, errors):
    # Если 3 раздел отсутствует
    if not groups:
        return

    # Проверяем префикс начала раздела
    if not groups[0].startswith('933'):
        errors.append(f"Раздел 3 должен начинаться с префикса 933 {groups[0]}")
        return

    # Проверяем период по допустимым значениям
    if len(groups[0]) >= 5:
        # Берём последние два символа в начале раздела
        period = groups[0][3:5]
        periodList = {'01', '11', '22', '33', '20', '25', '30', '04', '05'}
        if period not in periodList:
            errors.append(f"Некорректный период в группе {groups[0]}")

    isNotGroup = False

    # Проверка групп в разделе. После проверки префикса начинаем с 1 индекса массива [1:]
    for group in groups[1:]:
        # Значения уровней воды кодируются по правилам для группы 1HHHH раздела 1
        if group[0] in ('1', '2', '3'):
            groupReplace = '1' + group[1:]
            checkGroupOne(groupReplace, errors)
        # Значения расходов воды кодируются по правилам для группы 8kQQQQ раздела 1
        elif group[0] in ('4', '5', '6'):
            groupReplace = '8' + group[1:]
            checkGroupEight(groupReplace, errors)
        elif group[0] == '7':
            if not re.match(r'^7(0[1-9]|1[0-9]|2[0-9]|3[0-1])(0[0-9]|1[0-9]|2[0-3])$', group):
                errors.append(f"Неверный формат группы 7YYGG в разделе 3 {group}")
        else:
            errors.append(f"Недопустимая группа в разделе 3 {group}")
            isNotGroup = True

    if isNotGroup:
        return

    isCheckOrderGroup(groups, "раздела 3", errors)
    isCheckUqGroup(groups[1:], "Раздел 3", errors)

# Раздел 4
def checkChapterFour(groups, errors):
    # Если 4 раздел отсутствует
    if not groups:
        return

    # Проверяем префикс начала раздела
    if not groups[0].startswith('944'):
        errors.append(f"Раздел 4 должен начинаться с префикса 944 {groups[0]}")
        return

    # Проверяем даты
    if len(groups[0]) >= 5:
        dateChapterFour = groups[0][3:5]
        if not re.match(r'^(0[1-9]|1[0-9]|2[0-9]|3[0-1])$', dateChapterFour):
            errors.append(f"Некорректная дата в группе {groups[0]}")

    isNotGroup = False

    # Проверка групп в разделе. После проверки префикса начинаем с 1 индекса массива [1:]
    for group in groups[1:]:
        # Та же кодировка, что 1HHHH
        if group[0] in ('1', '2', '3', '4', '5', '6'):
            groupReplace = '1' + group[1:]
            checkGroupOne(groupReplace, errors)
        # Та же кодировка, что 8kQQQ
        elif group[0] in ('7', '8'):
            groupReplace = '8' + group[1:]
            checkGroupEight(groupReplace, errors)
        else:
            errors.append(f"Недопустимая группа в разделе 4 {group}")
            isNotGroup = True

    if isNotGroup:
        return

    isCheckOrderGroup(groups, "раздела 4", errors)
    isCheckUqGroup(groups[1:], "Раздел 4", errors)

# Раздел 5
def checkChapterFive(groups, errors):
    # Если 5 раздел отсутствует
    if not groups:
        return

    if not groups[0].startswith('955'):
        errors.append(f"Раздел 5 должен начинаться с префикса 955 {groups[0]}")
        return

    if len(groups[0]) >= 5:
        dateChapterFive = groups[0][3:5]
        if not re.match(r'^(0[1-9]|1[0-9]|2[0-9]|3[0-1])$', dateChapterFive):
            errors.append(f"Некорректная дата в группе {groups[0]}")

    isNotGroup = False

    for group in groups[1:]:
        if group[0] in ('1', '2', '3', '4', '5', '6', '7'):
            groupReplace = '8' + group[1:]
            checkGroupEight(groupReplace, errors)
        else:
            errors.append(f"Недопустимая группа в разделе 5 {group}")
            isNotGroup = True

    if isNotGroup:
        return

    isCheckOrderGroup(groups, "раздела 5", errors)
    isCheckUqGroup(groups[1:], "Раздел 5", errors)

# Раздел 6
def checkChapterSix(groups, errors):
    if not groups:
        return

    if not groups[0].startswith('966'):
        errors.append(f"Раздел 6 должен начинаться с префикса 966 {groups[0]}")
        return

    if len(groups[0]) >= 5:
        monthChapterSix = groups[0][3:5]
        if not re.match(r'^(0[1-9]|1[0-2])$', monthChapterSix):
            errors.append(f"Некорректный месяц в группе {groups[0]}")

    isNotGroup = False

    # Cсылки на первый раздел
    for group in groups[1:]:
        if group[0] == '1':
            checkGroupOne(group, errors)
        elif group[0] in ('2', '3'):
            groupReplace = '8' + group[1:]
            checkGroupEight(groupReplace, errors)
        elif group[0] == '4':
            # Максимальная глубина
            if not re.match(r'^4\d{4}$', group):
                errors.append(f"Неверный формат 4hhh в разделе 6 {group}")
        elif group[0] == '5':
            # День недели, часы наблюдений
            if not re.match(r'^5(0[1-9]|1[0-9]|2[0-9]|3[0-1])(0[0-9]|1[0-9]|2[0-3])$', group):
                errors.append(f"Неверный формат 5YYGG в разделе 6 {group}")
        elif group[0] == '6':
            # Направление ветра от 00 до 09 и скорость ветра (два числа)
            if not re.match(r'^6(0[0-9])\d{2}$', group):
                errors.append(f"Неверный формат 6ddff в разделе 6 {group}")
        elif group[0] == '7':
            # Направление волнения от 0 до 9, высота волн (два числа) и характеристика состояния поверхности водоема от 0 до 9
            if not re.match(r'^7[0-9]\d{2}[0-9]$', group):
                errors.append(f"Неверный формат 7dHHC в разделе 6 {group}")
        elif group[0] == '8':
            if not re.match(r'^8(0[1-9]|1[0-9]|2[0-9]|3[0-1])(0[0-9]|1[0-9]|2[0-3])$', group):
                errors.append(f"Неверный формат 8YYGG в разделе 6 {group}")
        else:
            errors.append(f"Недопустимая группа в разделе 6 {group}")
            isNotGroup = True

    if isNotGroup:
        return

    isCheckOrderGroup(groups, "раздела 6", errors)
    isCheckUqGroup(groups[1:], "Раздел 6", errors)

# Раздел 7
def checkChapterSeven(groups, errors):
    if not groups:
        return

    if not groups[0].startswith('977'):
        errors.append(f"Раздел 7 должен начинаться с префикса 977 {groups[0]}")
        return

    # Проверяем опознавательные цифры
    if len(groups[0]) >= 5:
        numberChapterSeven = groups[0][3:5]
        if not re.match(r'^(0[1-7])$', numberChapterSeven):
            errors.append(f"Некорректный номер подраздела {numberChapterSeven}")

        isNotGroup = False

        # Группы вроде бы зависят от номера подраздела (01-07), но вроде бы всё равно ссылаются на первый раздел
        for group in groups[1:]:
            if group[0] == '1':
                checkGroupOne(group, errors)
            elif group[0] == '2':
                checkGroupTwo(group, errors)
            elif group[0] == '5':
                checkGroupFive(group, errors)
            elif group[0] == '6':
                checkGroupSix(group, errors)
            elif group[0] == '8':
                checkGroupEight(group, errors)
            elif group[0] == '0':
                checkGroupZero(group, errors)
            else:
                errors.append(f"Недопустимая группа в разделе 7 {group}")
                isNotGroup = True

        if isNotGroup:
            return

        isCheckOrderGroup(groups, "раздела 7", errors)
        isCheckUqGroup(groups[1:], "Раздел 7", errors)

# Раздел 0 и разделение разделов
def checkZeroChapter(telegramText):
    # Массив, в который будут записываться все ошибки
    error = []
    groupPrefix = {'922', '933', '944', '955', '966', '977'}

    inputTelegram = telegramText.strip()
    if not inputTelegram:
        error.append("Телеграмма пуста")

    inputTelegram = re.sub(r'^hhzz\s*', '', inputTelegram, flags=re.I)

    # Проверка наличия =
    if not re.search(r'=', inputTelegram):
        error.append("Телеграмма должна содержать символ =")
        return False, error

    # Убираем = из телеграммы
    telegramSplit = inputTelegram.rstrip('=')

    # Разбиваем группы по пробелам
    groups = telegramSplit.split()

    # Символ / будем заменять на 0, ошибок не будет и проверки не полетят от непредвиденного символа
    groups = [re.sub(r'/', '0', group) for group in groups]

    if len(groups) < 2:
        error.append("Отсутствует весь или часть 0 раздела")
        return False, error

    # Обработка NIL
    if len(groups) >= 2 and groups[1].lower() == 'nil':
        indexStation = groups[0] if groups else "???"
        error.append(f"Станция {indexStation} не передала данные")
        return False, error

    # Проверка значений даты и индекса поста
    indexStation = groups[0]
    dateZeroChapter = groups[1]

    if not re.match(r'^\d{5}$', indexStation):
        error.append(f"Неверный формат индекса {indexStation}")

    if not re.match(r'(0[1-9]|1[0-9]|2[0-9]|3[0-1])(08|20|00)[1-7]$', dateZeroChapter):
        error.append(f"Неверный формат YYGGn {dateZeroChapter}")

    # Начинаем с момента после проверки 0 раздела, после даты
    groupRemain = groups[2:]
    if not groupRemain:
        error.append(f"Кроме индекса поста и даты ничего не передано")
        return False, error

    # Массив для хранения всех разделов
    chapters = []
    # Массив с текущим разделом
    current = []

    # Перебор каждой группы
    for groupStart in groupRemain:
        isNewChapter = False
        isPrefixChapter = groupStart[:3] in groupPrefix

        if not current:
            isNewChapter = True
        elif isPrefixChapter:
            # Если встретили префикс, то начинаем новый раздел
            isNewChapter = True

        if isNewChapter:
            if current:
                chapters.append(current)
            current = [groupStart]
        else:
            current.append(groupStart)

    # Добавляем последний раздел
    if current:
        chapters.append(current)

    # Проверка порядка разделов
    isCheckOrderChapter(chapters, error)

    # Вдруг разделы неправильно определились
    print("\nОтладка: разбиения на разделы")
    for i, chapter in enumerate(chapters):
        print(f"Раздел {i + 1}: {chapter}")
    print("\n")

    # Обрабатываем каждый раздел
    for chapter in chapters:
        # Если раздел пустой, то пропускаем
        if not chapter:
            continue
        # Берем первую группу раздела
        currentSection = chapter[0]

        # Проверяем по первой цифре или префиксу раздел и вызываем функцию с проверкой корректности
        if currentSection.startswith('1'):
            checkChapterOneTwo(chapter, error)
        elif currentSection.startswith('922'):
            # Передаем без 922YY, потому что общий метод с 1 разделом
            checkChapterOneTwo(chapter[1:], error)
        elif currentSection.startswith('933'):
            checkChapterThree(chapter, error)
        elif currentSection.startswith('944'):
            checkChapterFour(chapter, error)
        elif currentSection.startswith('955'):
            checkChapterFive(chapter, error)
        elif currentSection.startswith('966'):
            checkChapterSix(chapter, error)
        elif currentSection.startswith('977'):
            checkChapterSeven(chapter, error)
        else:
            error.append("Неизвестный раздел")

    success = len(error) == 0
    return success, error

# Разметка
class TelegramCheck(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10

        self.textInput = TextInput(
            hint_text='Введите телеграмму',
            multiline=True,
            size_hint_y=0.6
        )
        self.add_widget(self.textInput)

        self.validateButton = Button(
            text='Проверить',
            size_hint_y=0.1
        )
        self.validateButton.bind(on_press=self.checkTelegram)
        self.add_widget(self.validateButton)

        self.scrollView = ScrollView(
            size_hint_y=0.3,
            do_scroll_x=False,
            do_scroll_y=True
        )
        self.resultLabel = Label(
            halign='left',
            valign='top',
            size_hint_y=None,
            text_size=(self.scrollView.width - 20, None)
        )
        self.resultLabel.bind(
            texture_size=lambda instance, value: setattr(instance, 'height', value[1]),
            width=lambda instance, value: setattr(instance, 'text_size', (self.scrollView.width - 20, None))
        )
        self.scrollView.add_widget(self.resultLabel)
        self.add_widget(self.scrollView)

    def checkMultipleTelegram(self, inputTelegram):
        # Проверяем наличие HHZZ в начале
        if not re.search(r'^hhzz', inputTelegram.lower()):
            return [{
                'number': 1,
                'station': "???",
                'success': False,
                'errors': ["Отсутствует кодировка HHZZ"]
            }]

        # Убираем HHZZ из начала текста
        inputTextWithoutHhzz = re.sub(r'^hhzz\s*', '', inputTelegram, flags=re.I)

        # Убираем пустые строки и разбиваем по знаку =
        telegrams = [telegram.strip() for telegram in inputTextWithoutHhzz.split('=') if telegram.strip()]

        # Массив для хранения результатов всех телеграмм
        allReports = []

        for telegramIndex, telegramText in enumerate(telegrams, start=1):
            # Снова добавляем знак =, чтобы не было ошибки об его отсутствии
            telegramWithEqual = telegramText + '='

            # Вызываем функцию проверки для каждой телеграммы
            isValid, errorList = checkZeroChapter(telegramWithEqual)

            # Определяем индекс станции
            stationMatch = re.match(r'^(\d{5})', telegramText)
            stationIndex = stationMatch.group(1) if stationMatch else "неизвестно"

            # Сохраняем результат текущей телеграммы
            allReports.append({
                'number': telegramIndex,  # Порядковый номер телеграммы
                'station': stationIndex,  # Индекс станции
                'success': isValid,  # Есть ли ошибки
                'errors': errorList  # Список с описанием ошибок
            })

        return allReports

    def checkTelegram(self, instance):
        telegramText = self.textInput.text

        reports = self.checkMultipleTelegram(telegramText)

        # Список строк для вывода
        outputLines = []

        for report in reports:
            if report['success']:
                outputLines.append(f"Телеграмма {report['number']} ({report['station']}): Ошибок нет")
            else:
                outputLines.append(f"Телеграмма {report['number']} ({report['station']}):")
                for error in report['errors']:
                    outputLines.append(f"  • {error}")

        self.resultLabel.text = "\n".join(outputLines)

class TelegramCheckApp(App):
    def build(self):
        return TelegramCheck()

if __name__ == '__main__':
    TelegramCheckApp().run()