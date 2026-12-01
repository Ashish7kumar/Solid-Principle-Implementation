"""SRP: only sums perimeters.
ISP: accepts only shapes that implement HasPerimeter."""
from interfaces import HasPerimeter


# Adds up the perimeters of a list of shapes that support perimeter.
class PerimeterCalculator:
    # Return the sum of perimeter() for every shape in the list.
    def total_perimeter(self, shapes: list[HasPerimeter]) -> float:
        return sum(s.perimeter() for s in shapes)
