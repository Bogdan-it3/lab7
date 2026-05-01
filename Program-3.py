import csv
import matplotlib.pyplot as plt
import matplotlib
from datetime import date

matplotlib.rcParams['font.family'] = 'DejaVu Sans'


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


def get_age_category(age):
    if age < 18:
        return "До 18"
    elif age <= 45:
        return "18-45"
    elif age <= 70:
        return "45-70"
    else:
        return "Старше 70"


try:
    rows = []
    with open("employees.csv", "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    print("Ok")
except FileNotFoundError:
    print("Помилка: файл employees.csv не знайдено")
    exit()
except Exception as e:
    print("Помилка при відкритті CSV файлу:", str(e))
    exit()

male = 0
female = 0
for row in rows:
    if row["Стать"] == "Чоловіча":
        male = male + 1
    else:
        female = female + 1

print()
print("=== Кількість за статтю ===")
print("Чоловіків:", male)
print("Жінок:", female)

# діаграма статі
plt.figure(figsize=(6, 6))
plt.pie([male, female], labels=["Чоловіча", "Жіноча"],
        autopct="%1.1f%%", colors=["#378ADD", "#D4537E"])
plt.title("Розподіл за статтю")
plt.savefig("chart_gender.png", bbox_inches="tight")
plt.show()

# рахуємо вікові категорії
categories = {"До 18": 0, "18-45": 0, "45-70": 0, "Старше 70": 0}
for row in rows:
    age = get_age(row["Дата народження"])
    cat = get_age_category(age)
    categories[cat] = categories[cat] + 1

print()
print("=== Кількість за віковими категоріями ===")
for cat in categories:
    print(cat + ":", categories[cat])


plt.figure(figsize=(8, 5))
plt.bar(list(categories.keys()), list(categories.values()),
        color=["#9FE1CB", "#378ADD", "#F0997B", "#AFA9EC"])
plt.title("Розподіл за віковими категоріями")
plt.xlabel("Вікова категорія")
plt.ylabel("Кількість")
for i, val in enumerate(categories.values()):
    plt.text(i, val + 2, str(val), ha="center")
plt.savefig("chart_age.png", bbox_inches="tight")
plt.show()


gender_age = {
    "До 18": {"Чоловіча": 0, "Жіноча": 0},
    "18-45": {"Чоловіча": 0, "Жіноча": 0},
    "45-70": {"Чоловіча": 0, "Жіноча": 0},
    "Старше 70": {"Чоловіча": 0, "Жіноча": 0}
}

for row in rows:
    age = get_age(row["Дата народження"])
    cat = get_age_category(age)
    gender_age[cat][row["Стать"]] = gender_age[cat][row["Стать"]] + 1

print()
print("=== Стать по вікових категоріях ===")
for cat in gender_age:
    print(cat + ": чоловіків —", gender_age[cat]["Чоловіча"],
          ", жінок —", gender_age[cat]["Жіноча"])


cats = list(gender_age.keys())
males = [gender_age[c]["Чоловіча"] for c in cats]
females = [gender_age[c]["Жіноча"] for c in cats]

x = range(len(cats))
width = 0.35

plt.figure(figsize=(9, 5))
bars1 = plt.bar([i - width/2 for i in x], males, width, label="Чоловіча", color="#378ADD")
bars2 = plt.bar([i + width/2 for i in x], females, width, label="Жіноча", color="#D4537E")

plt.title("Розподіл за статтю і віковою категорією")
plt.xlabel("Вікова категорія")
plt.ylabel("Кількість")
plt.xticks(list(x), cats)
plt.legend()

for bar in bars1:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             str(bar.get_height()), ha="center", fontsize=9)
for bar in bars2:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             str(bar.get_height()), ha="center", fontsize=9)

plt.savefig("chart_gender_age.png", bbox_inches="tight")
plt.show()