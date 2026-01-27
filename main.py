import random

x1 = random.randint(-10, 0)
y1 = random.randint(-10, 0)

x2 = random.randint(1, 10)
y2 = random.randint(1, 10)

print("Координати прямокутника:")
print(f"Нижній лівий кут: ({x1}, {y1})")
print(f"Верхній правий кут: ({x2}, {y2})")

x = float(input("Введіть координату X точки: "))
y = float(input("Введіть координату Y точки: "))

if x1 <= x <= x2 and y1 <= y <= y2:
    print("✅ Точка знаходиться ВСЕРЕДИНІ прямокутника")
else:
    print("❌ Точка знаходиться ПОЗА прямокутником")