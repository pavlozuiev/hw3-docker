import numpy as np

print("Завдання 1: Створення масиву")
# Генеруємо 200 чисел від -100 до 100
data_array = np.random.randint(-100, 101, size=200)
print("Перші 20 елементів початкового масиву:")
print(data_array[:20])

print("\nЗавдання 2: Фільтрація додатних чисел")
# Створюємо маску умова data_array > 0 і застосовуємо її
positive_numbers = data_array[data_array > 0]
print(f"Знайдено додатних чисел: {len(positive_numbers)}")
print("Перші 15 додатних чисел:")
print(positive_numbers[:15])

print("\nЗавдання 3: Заміна від'ємних значень на нулі")
# Використовуємо маску data_array < 0, щоб замінити значення прямо в масиві
data_array[data_array < 0] = 0
print("Перші 20 елементів після заміни від'ємних на нулі:")
print(data_array[:20])

print("\nЗавдання 4: Середнє значення")
# Обчислюємо середнє значення зміненого масиву
mean_value = np.mean(data_array)
print(f"Середнє значення отриманого масиву: {mean_value}")
