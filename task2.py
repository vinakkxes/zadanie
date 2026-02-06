grades = [5, 4, 3, 5, 2, 4, 5, 3, 4, 5, 2, 3, 5, 4, 2]

print("Исходный список оценок:", grades)

from collections import Counter
grade_counts = Counter(grades)
print("\n1. Количество каждой оценки:")
for grade in sorted(grade_counts.keys()):
    print(f"   Оценка {grade}: {grade_counts[grade]} студент(ов)")

average = sum(grades) / len(grades)
print(f"\n2. Средний балл: {average:.2f}")

sorted_grades = sorted(grades)
n = len(sorted_grades)
if n % 2 == 1:
    median = sorted_grades[n // 2]
else:
    median = (sorted_grades[n // 2 - 1] + sorted_grades[n // 2]) / 2
print(f"3. Медиана оценок: {median}")

passed_count = sum(1 for grade in grades if grade >= 3)
print(f"4. Студентов сдали (оценка ≥ 3): {passed_count}")

positive_grades = [grade for grade in grades if grade >= 3]
print(f"5. Список положительных оценок (≥ 3): {positive_grades}")

sorted_by_frequency = sorted(grade_counts.items(), key=lambda x: x[1], reverse=True)
print("6. Оценки, отсортированные по частоте встречаемости:")

for grade, count in sorted_by_frequency:
    print(f"   Оценка {grade}: {count} раз(а)")
