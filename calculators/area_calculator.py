"""SRP: only sums areas.
OCP: depends on HasArea, not concrete shapes, so new shapes need no changes here."""
from interfaces import HasArea


# Adds up the areas of a list of shapes. Knows nothing about specific shapes.
class AreaCalculator:
    # Return the sum of area() for every shape in the list.
    def total_area(self, shapes: list[HasArea]) -> float:
        return sum(s.area() for s in shapes)
