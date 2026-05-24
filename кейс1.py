from datetime import datetime
import calendar

# Словарь с сегментами для цифр
digits = {
    '0': [" *** ", "*   *", "*   *", "*   *", " *** "],
    '1': ["  *  ", " **  ", "  *  ", "  *  ", " *** "],
    '2': [" *** ", "   * ", " *** ", "*    ", " *** "],
    '3': [" *** ", "   * ", " *** ", "   * ", " *** "],
    '4': ["*   *", "*   *", " *** ", "   * ", "   * "],
    '5': [" *** ", "*    ", " *** ", "   * ", " *** "],
    '6': [" *** ", "*    ", " *** ", "*   *", " *** "],
    '7': [" *** ", "   * ", "   * ", "   * ", "   * "],
    '8': [" *** ", "*   *", " *** ", "*   *", " *** "],
    '9': [" *** ", "*   *", " *** ", "   * ", " *** "],
    ' ': ["     ", "     ", "     ", "     ", "     "]
}

def den_nedeli(den, mesyac, god):
    # Возвращает день недели
    try:
        data = datetime(god, mesyac, den)
        return calendar.day_name[data.weekday()]
    except:
        return None

def visokosny(god):
    # Проверка на високосный год
    if (god % 4 == 0 and god % 100 != 0) or (god % 400 == 0):
        return True
    else:
        return False

def vozrast(den, mesyac, god):
    # Считает возраст
    segodnya = datetime.now()
    data_rozhdeniya = datetime(god, mesyac, den)
    let = segodnya.year - data_rozhdeniya.year
    if (segodnya.month, segodnya.day) < (data_rozhdeniya.month, data_rozhdeniya.day):
        let = let - 1
    return let

def pechat_zvezdami(den, mesyac, god):
    # Печатает дату звёздочками
    data_str = f"{den:02d} {mesyac:02d} {god}"
    for i in range(5):
        stroka = ""
        for simvol in data_str:
            if simvol in digits:
                stroka = stroka + digits[simvol][i] + " "
            else:
                stroka = stroka + digits[' '][i] + " "
        print(stroka)

# Основная программа
print("=== Программа для вывода даты рождения звёздочками ===")

# Ввод даты с проверкой
while True:
    try:
        den = int(input("Введите день рождения (1-31): "))
        mesyac = int(input("Введите месяц рождения (1-12): "))
        god = int(input("Введите год рождения: "))
        
        # Проверка на корректность даты
        datetime(god, mesyac, den)
        break
    except:
        print("Ошибка! Введите правильную дату.\n")

# День недели
dow = den_nedeli(den, mesyac, god)
if dow:
    print("\nДень недели: " + dow)
else:
    print("Некорректная дата!")

# Високосность
if visokosny(god):
    print("Год " + str(god) + " — високосный")
else:
    print("Год " + str(god) + " — не високосный")

# Возраст
let = vozrast(den, mesyac, god)
print("Ваш возраст: " + str(let) + " лет")

# Вывод звёздочками
print("\nВаша дата рождения на электронном табло:\n")
pechat_zvezdami(den, mesyac, god)
