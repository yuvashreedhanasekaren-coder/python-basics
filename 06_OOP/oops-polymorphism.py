import math
class Shape:
    def area(self):
        return 0  # Default area

# Child class for Rectangle
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * self.width + self.height

# Child class for Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius 

# --- Usage ---
l=int(input("Enter l:"))
w=int(input("Enter w:"))
rect = Rectangle(l, w)
print("Rectangle Area:", rect.area())
print("Rectangle Perimeter:",rect.perimeter())

circle = Circle(4)
print("Circle Area:", round(circle.area(), 2))
print("Circle Perimeter:",(circle.perimeter()))


