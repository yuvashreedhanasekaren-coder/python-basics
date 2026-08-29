#import ABC

class Shape(ABC):   #This is an abstract base class
    @abstractmethod
    def get_area(self):
        pass  # No implementation

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def get_area(self):
        return 3.14 * self.radius * self.radius

#Now this works:
circle = Circle(5)
print(circle.get_area())

class Square(Shape):
    def get_area():
        pass

s = Square()        #Error: Can't instantiate without get_area()'''
