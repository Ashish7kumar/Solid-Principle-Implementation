"""Fixed demo (no input needed):  python demo.py"""
from interfaces import HasPerimeter
from shapes import Rectangle, Circle
from extensions import Rhombus, Ellipse
from calculators import AreaCalculator, PerimeterCalculator

# Create one of each shape.
shapes = [Rectangle(4, 5), Circle(3), Rhombus(6, 8), Ellipse(2, 3)]

# Total area works for every shape because all implement HasArea.
print("Total area:", round(AreaCalculator().total_area(shapes), 2))

# Ellipse is skipped: it does not implement HasPerimeter.
with_perimeter = [s for s in shapes if isinstance(s, HasPerimeter)]
print("Total perimeter:", round(PerimeterCalculator().total_perimeter(with_perimeter), 2))
