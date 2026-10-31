import math


class Shape:
    def __init__(self, color):
        self.color = color

    def area(self):
        raise NotImplementedError


class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2


class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


shapes = [
    Circle("синій", 4),
    Rectangle("червоний", 5, 10),
]

for shape in shapes:
    print(f"колір: {shape.color}")
    print(f"Пліщаща: {shape.area():.2f}\n")