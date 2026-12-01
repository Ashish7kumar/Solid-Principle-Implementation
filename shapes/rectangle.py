"""SRP: Rectangle is only responsible for rectangle geometry."""
from interfaces import HasArea, HasPerimeter


# A rectangle defined by width and height. Supports area and perimeter.
class Rectangle(HasArea, HasPerimeter):
    # Store the width and height of the rectangle.
    def __init__(self, width, height):
        self.width, self.height = width, height

    # Area of a rectangle = width * height.
    def area(self):
        return self.width * self.height

    # Perimeter of a rectangle = 2 * (width + height).
    def perimeter(self):
        return 2 * (self.width + self.height)
