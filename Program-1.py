import csv
import random
from faker import Faker
from datetime import date

fake = Faker(locale='uk_UA')


male_patronymics = [
    "Олександрович", "Іванович", "Петрович", "Миколайович", "Васильович",
    "Сергійович", "Андрійович", "Дмитрович", "Юрійович", "Олегович",
    "Михайлович", "Романович", "Ігорович", "Богданович", "Тарасович",
    "Григорович", "Максимович", "Владиславович", "Ярославович", "Євгенович"
]

female_patronymics = [
    "Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Василівна",
    "Сергіївна", "Андріївна", "Дмитрівна", "Юріївна", "Олегівна",
    "Михайлівна", "Романівна", "Ігорівна", "Богданівна", "Тарасівна",
    "Григорівна", "Максимівна", "Владиславівна", "Ярославівна", "Євгенівна"
]

positions = [
    "Програміст", "Бухгалтер", "Менеджер", "Аналітик", "Дизайнер",
    "Юрист", "Економіст", "Маркетолог", "Інженер", "Технолог",
    "Керівник відділу", "Секретар", "Адміністратор", "Консультант", "Фахівець"
]

departments = [
    "Відділ IT", "Бухгалтерія", "Відділ продажів", "Відділ маркетингу",
    "Юридичний відділ", "Відділ кадрів", "Фінансовий відділ",
    "Відділ логістики", "Технічний відділ", "Адміністративний відділ"
]

total = 500
female_count = int(total * 0.4)
male_count = total - female_count

rows = []

for i in range(female_count):
    last = fake.last_name_female()
    first = fake.first_name_female()
    middle = random.choice(female_patronymics)
    birth_year = random.randint(1946, 2011)
    birth_month = random.randint(1, 12)
    birth_day = random.randint(1, 28)
    birth_date = date(birth_year, birth_month, birth_day)
    rows.append({
        "Прізвище": last,
        "Ім'я": first,
        "По батькові": middle,
        "Стать": "Жіноча",
        "Дата народження": birth_date.strftime("%d.%m.%Y"),
        "Посада": random.choice(positions),
        "Відділ": random.choice(departments)
    })

for i in range(male_count):
    last = fake.last_name_male()
    first = fake.first_name_male()
    middle = random.choice(male_patronymics)
    birth_year = random.randint(1946, 2011)
    birth_month = random.randint(1, 12)
    birth_day = random.randint(1, 28)
    birth_date = date(birth_year, birth_month, birth_day)
    rows.append({
        "Прізвище": last,
        "Ім'я": first,
        "По батькові": middle,
        "Стать": "Чоловіча",
        "Дата народження": birth_date.strftime("%d.%m.%Y"),
        "Посада": random.choice(positions),
        "Відділ": random.choice(departments)
    })

random.shuffle(rows)

with open("employees.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження", "Посада", "Відділ"])
    writer.writeheader()
    writer.writerows(rows)

print("Ok — файл employees.csv створено з", total, "записами")
print("Жіночих:", female_count)
print("Чоловічих:", male_count)