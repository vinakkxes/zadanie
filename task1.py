import random

numbers = [random.randint(1, 100) for _ in range(10)]

print("1. Список:", numbers)

print("2. Сумма всех элементов:", sum(numbers))

print("3. Максимальный элемент:", max(numbers))
print("   Минимальный элемент:", min(numbers))

sorted_asc = sorted(numbers)
print("4. Сортировка по возрастанию:", sorted_asc)

sorted_desc = sorted(numbers, reverse=True)
print("5. Сортировка по убыванию:", sorted_desc)

squares = [x**2 for x in numbers]
print("6. Квадраты элементов:", squares)

odd_numbers = [x for x in numbers if x % 2 != 0]
print("7. Список без четных чисел:", odd_numbers)
