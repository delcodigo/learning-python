from math import pi

class Shape:
  def get_area(self):
    pass

  def print_area(self):
    print(f"The area of the shape is {self.get_area()}")

class Circle(Shape):
  def __init__(self, radius):
    super().__init__()
    self.radius = radius

  def get_area(self):
    return pi * self.radius ** 2

class Rectangle(Shape):
  def __init__(self, length, height):
    super().__init__()
    self.length = length
    self.height = height
  
  def get_area(self):
    return self.length * self.height

shape: Shape = Circle(9)
shape.print_area()

shape = Rectangle(10, 5)
shape.print_area()
