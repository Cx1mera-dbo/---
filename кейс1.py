from datetime import datetime
import calendar

# Словарь с сегментами для цифр (7-сегментный стиль упрощённо)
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

def day_of_week(day, month, year):
    """Возвращает день недели для заданной даты"""
    try:
        date_obj = datetime(year, month, day)
        return calendar.day_name[date_obj.weekday()]
    except ValueError:
        return None

def is_leap_year(year):
    """Проверяет, является ли год високосным"""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def calculate_age(day, month, year):
    """Вычисляет текущий возраст пользователя"""
    today = datetime.now()
    birth_date = datetime(year, month, day)
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age

def print_star_date(day, month, year):
    """Выводит дату в формате дд мм гггг звёздочками"""
    date_str = f"{day:02d} {month:02d} {year}"
    # Собираем по строкам
    for row in range(5):
        line = ""
        for ch in date_str:
            if ch in digits:
                line += digits[ch][row] + " "
            else:
                line += digits[' '][row] + " "
        print(line)

def main():
    print("=== Стилистическое преобразование чисел ===")
    
    # Ввод данных с проверкой
    while True:
        try:
            day = int(input("Введите день рождения (1-31): "))
            month = int(input("Введите месяц рождения (1-12): "))
            year = int(input("Введите год рождения (например, 1990): "))
            
            # Простая проверка корректности даты
            datetime(year, month, day)
            break
        except ValueError:
            print("Ошибка! Введите корректную дату.\n")
    
    # Функции
    dow = day_of_week(day, month, year)
    if dow:
        print(f"\n📅 День недели: {dow}")
    else:
        print("\n❌ Некорректная дата!")
        return
    
    leap = "високосный" if is_leap_year(year) else "не високосный"
    print(f"📆 Год {year} — {leap}")
    
    age = calculate_age(day, month, year)
    print(f"🎂 Ваш возраст: {age} лет")
    
    print("\n✨ Ваша дата рождения на электронном табло:\n")
    print_star_date(day, month, year)

if __name__ == "__main__":
    main()
