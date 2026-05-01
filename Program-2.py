import csv
import openpyxl
from datetime import date

def get_age(birth_date_str):
    try:
        day, month, year = map(int, birth_date_str.split("."))
        birth = date(year, month, day)
        today = date.today()
        age = today.year - birth.year
        if (today.month, today.day) < (birth.month, birth.day):
            age = age - 1
        return age
    except:
        return 0

try:
    rows = []
    with open("employees.csv", "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
except FileNotFoundError:
    print("Помилка: файл employees.csv не знайдено")
    exit()
except Exception as e:
    print("Помилка при відкритті CSV файлу:", str(e))
    exit()


try:
    wb = openpyxl.Workbook()


    ws_all = wb.active
    ws_all.title = "all"
    headers = ["Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження", "Посада", "Відділ"]
    ws_all.append(headers)
    for row in rows:
        ws_all.append([row["Прізвище"], row["Ім'я"], row["По батькові"],
                       row["Стать"], row["Дата народження"], row["Посада"], row["Відділ"]])

    age_headers = ["Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження", "Вік", "Посада", "Відділ"]

    ws_young = wb.create_sheet("younger_18")
    ws_young.append(age_headers)

    ws_18_45 = wb.create_sheet("18-45")
    ws_18_45.append(age_headers)

    ws_45_70 = wb.create_sheet("45-70")
    ws_45_70.append(age_headers)

    ws_old = wb.create_sheet("older_70")
    ws_old.append(age_headers)

    for row in rows:
        age = get_age(row["Дата народження"])
        data = [row["Прізвище"], row["Ім'я"], row["По батькові"],
                row["Стать"], row["Дата народження"], age, row["Посада"], row["Відділ"]]

        if age < 18:
            ws_young.append(data)
        elif age <= 45:
            ws_18_45.append(data)
        elif age <= 70:
            ws_45_70.append(data)
        else:
            ws_old.append(data)

    wb.save("employees.xlsx")
    print("Ok")

except Exception as e:
    print("Помилка при створенні XLSX файлу:", str(e))