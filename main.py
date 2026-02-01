import re

#функция для извлечения дат
def re_date(text):
    pattern = r'\b\d{4}.\d{2}.\d{2}\b'
    dates = re.findall(pattern, text)

    return dates

if __name__ == '__main__':
    input_date = input('Введите даты в формате гггг.мм.дд: ')
    found_date = re_date(input_date)
    if found_date:
        print(f"Найдены даты: {found_date}")
    else:
        print("Даты отсутствуют.")