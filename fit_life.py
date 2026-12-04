from math import isfinite

WATER_PER_KG = 30
ML_PER_LITER = 1000

print("Привет! Я бот FitLife.")

try:
    user_name = input("Как вас зовут? ").strip()
    user_age = int(input("Сколько вам лет? "))
    user_weight = float(
        input("Какой у вас вес в килограммах? ").replace(",", ".")
    )
    user_height = float(
        input("Какой у вас рост в метрах (например, 1,75)? ").replace(",", ".")
    )

    if (
        not user_name
        or user_age <= 0
        or not isfinite(user_weight)
        or user_weight <= 0
        or not isfinite(user_height)
        or user_height <= 0
    ):
        raise ValueError

    bmi = round(user_weight / (user_height ** 2), 1)
    water_ml = user_weight * WATER_PER_KG
    water_l = water_ml / ML_PER_LITER
    if not isfinite(bmi) or not isfinite(water_l):
        raise OverflowError
except ValueError:
    print("Введите имя и положительные числа. Возраст укажите целым числом.")
except (OverflowError, ZeroDivisionError):
    print("С такими значениями расчёт невозможен. Проверьте вес и рост.")
except EOFError:
    print("Для расчёта нужны имя, возраст, вес и рост.")
else:
    print(f"\nОтчёт для пользователя {user_name}, возраст: {user_age}")
    print(f"Индекс массы тела: {bmi:.1f}")
    print(f"Рекомендуемая норма воды: {water_l:.2f} л в день")
    print("\nРасчёт окончен. Будьте здоровы!")
