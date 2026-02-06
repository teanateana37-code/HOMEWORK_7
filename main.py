import random


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Rectangle:
    def __init__(self):
        self.bottom_left = Point(
            random.randint(-10, 0),
            random.randint(-10, 0)
        )
        self.top_right = Point(
            random.randint(1, 10),
            random.randint(1, 10)
        )

    def show(self):
        print("Координати прямокутника:")
        print(f"Нижній лівий кут: ({self.bottom_left.x}, {self.bottom_left.y})")
        print(f"Верхній правий кут: ({self.top_right.x}, {self.top_right.y})")

    def contains(self, point):
        return (
            self.bottom_left.x <= point.x <= self.top_right.x and
            self.bottom_left.y <= point.y <= self.top_right.y
        )

rect = Rectangle()
rect.show()

x = float(input("Введіть координату X точки: "))
y = float(input("Введіть координату Y точки: "))

p = Point(x, y)

if rect.contains(p):
    print("✅ Точка знаходиться ВСЕРЕДИНІ прямокутника")
else:
    print("❌ Точка знаходиться ПОЗА прямокутником")