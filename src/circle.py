from src.figure import Figure
import math


class Circle(Figure):
    def __init__(self, r):
        if r <= 0:
            raise ValueError("Радиус круга должен быть положительным числом")
        self.r = r

    @property
    def area(self):
        return math.pi * self.r ** 2

    @property
    def perimeter(self):
        return 2 * math.pi * self.r