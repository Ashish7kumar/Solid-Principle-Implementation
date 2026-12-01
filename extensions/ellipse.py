"""OCP: added as a NEW file - no existing file was modified.
ISP: implements HasArea only - no empty/fake perimeter method."""
import math
from interfaces import HasArea


# An ellipse defined by its two semi-axes. Supports area only
# (its perimeter has no simple formula, so it does not implement HasPerimeter).
class Ellipse(HasArea):
    # Store the two semi-axis lengths.
    def __init__(self, a, b):
        self.a, self.b = a, b

    # Area of an ellipse = pi * a * b.
    def area(self):
        return math.pi * self.a * self.b
