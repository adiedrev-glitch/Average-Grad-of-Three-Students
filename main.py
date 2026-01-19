import math

student1 = input("Въведете името на първия ученик: ")
student2 = input("Въведете името на втория ученик: ")
student3 = input("Въведете името на третия ученик: ")

x1 = int(input(f"Въведете първата оценка на {student1}: "))
y1 = int(input(f"Въведете втората оценка на {student1}: "))
z1 = int(input(f"Въведете третата оценка на {student1}: "))
x = (x1 + y1 + z1) / 3

x2 = int(input(f"Въведете първата оценка на {student2}: "))
y2 = int(input(f"Въведете втората оценка на {student2}: "))
z2 = int(input(f"Въведете третата оценка на {student2}: "))
y = (x2 + y2 + z2) / 3

x3 = int(input(f"Въведете първата оценка на {student3}: "))
y3 = int(input(f"Въведете втората оценка на {student3}: "))
z3 = int(input(f"Въведете третата оценка на {student3}: "))
z = (x3 + y3 + z3) / 3

if x > 5.50:
    print(f"{student1} има среден успех Отличен")
else:
    print(f"{student1} не е със среден успех Отличен")

if y > 5.50:
    print(f"{student2} има среден успех Отличен")
else:
    print(f"{student2} не е със среден успех Отличен")

if z > 5.50:
    print(f"{student3} има среден успех Отличен")
else:
    print(f"{student3} не е със среден успех Отличен")
