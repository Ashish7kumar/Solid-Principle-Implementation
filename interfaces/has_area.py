"""ISP + SRP: this interface has ONE responsibility - computing an area."""
from abc import ABC, abstractmethod


# Contract for any shape that can calculate its own area.
# Classes that implement it must provide area().
class HasArea(ABC):
    # Return the area of the shape as a number. Implemented by each shape.
    @abstractmethod
    def area(self) -> float: ...
