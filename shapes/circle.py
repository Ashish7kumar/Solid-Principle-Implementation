"""SRP: Circle is only responsible for circle geometry."""
import math
from interfaces import HasArea, HasPerimeter


# A circle defined by its radius. Supports area and perimeter (circumference).
class Circle(HasArea, HasPerimeter):
    # Store the radius of the circle.
    def __init__(self, radius):
        self.radius = radius

    # Area of a circle = pi * radius^2.
    def area(self):
        return math.pi * self.radius ** 2

    # Perimeter (circumference) of a circle = 2 * pi * radius.
    def perimeter(self):
        return 2 * math.pi * self.radius
