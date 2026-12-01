"""OCP: added as a NEW file - no existing file was modified.
Has both capabilities (area + perimeter)."""
import math
from interfaces import HasArea, HasPerimeter


# A rhombus defined by its two diagonals. Supports area and perimeter.
class Rhombus(HasArea, HasPerimeter):
    # Store the lengths of the two diagonals.
    def __init__(self, d1, d2):
        self.d1, self.d2 = d1, d2

    # Area of a rhombus = (d1 * d2) / 2.
    def area(self):
        return self.d1 * self.d2 / 2

    # The diagonals cross at right angles, so each side is the hypotenuse of a
    # right triangle with legs d1/2 and d2/2. Perimeter = 4 * side.
    def perimeter(self):
        side = math.sqrt((self.d1 / 2) ** 2 + (self.d2 / 2) ** 2)
        return 4 * side
