"""ISP + SRP: separate from HasArea, so a shape that has no perimeter
is never forced to implement one."""
from abc import ABC, abstractmethod


# Contract for any shape that can calculate its perimeter.
# Kept separate from HasArea so shapes only implement what they support.
class HasPerimeter(ABC):
    # Return the perimeter of the shape as a number. Implemented by each shape.
    @abstractmethod
    def perimeter(self) -> float: ...
