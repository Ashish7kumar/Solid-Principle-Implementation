"""Terminal app (client code): add shapes, then calculate area and perimeter.

It only uses HasArea / HasPerimeter, so the calculators need no changes.
To make a new shape available in the menu, add one line to SHAPE_MENU.
"""
from interfaces import HasPerimeter
from shapes import Rectangle, Circle
from extensions import Rhombus, Ellipse
from calculators import AreaCalculator, PerimeterCalculator

# Shapes offered in the menu: key -> (display name, class, names of the numbers to ask for).
SHAPE_MENU = {
    "1": ("Rectangle", Rectangle, ["width", "height"]),
    "2": ("Circle", Circle, ["radius"]),
    "3": ("Rhombus", Rhombus, ["diagonal 1", "diagonal 2"]),
    "4": ("Ellipse", Ellipse, ["semi-axis a", "semi-axis b"]),
}


# Ask the user for one number and keep asking until it is a positive number.
def ask_number(label):
    while True:
        text = input(f"  Enter {label}: ").strip()
        try:
            value = float(text)
            if value > 0:
                return value
        except ValueError:
            pass
        print("  Please enter a number greater than 0.")


# Return text like "area = 20.00   perimeter = 18.00" for one shape.
# Shapes without a perimeter (ISP) show "perimeter = not supported".
def describe_shape(shape):
    text = f"area = {shape.area():.2f}"
    if isinstance(shape, HasPerimeter):
        text += f"   perimeter = {shape.perimeter():.2f}"
    else:
        text += "   perimeter = not supported"
    return text


# Let the user pick a shape, enter its sizes, and add it to the list.
# Right after adding, it prints that shape's area and perimeter.
# Rejects invalid sizes with a friendly message.
def add_shape(shapes):
    print("\nWhich shape?")
    for key, (name, _, _) in SHAPE_MENU.items():
        print(f"  {key}. {name}")
    choice = input("Choice: ").strip()
    if choice not in SHAPE_MENU:
        print("Invalid choice.")
        return
    name, shape_class, fields = SHAPE_MENU[choice]
    values = [ask_number(f) for f in fields]
    try:
        shape = shape_class(*values)
        shape.area()  # fails now (not later) for invalid sizes
    except ValueError:
        print("Those sizes do not make a valid shape.")
        return
    shapes.append((name, shape))
    print(f"Added {name}: {describe_shape(shape)}")


# Print every shape with its area and perimeter (or "not supported").
def list_shapes(shapes):
    if not shapes:
        print("\nNo shapes yet.")
        return
    print()
    for i, (name, shape) in enumerate(shapes, 1):
        print(f"{i}. {name:<10} {describe_shape(shape)}")


# Print the total area of all added shapes.
def show_total_area(shapes):
    if not shapes:
        print("\nNo shapes yet.")
        return
    total = AreaCalculator().total_area([s for _, s in shapes])
    print(f"\nTotal area: {total:.2f}")


# Print the total perimeter of all added shapes that support perimeter,
# and how many shapes were counted.
def show_total_perimeter(shapes):
    if not shapes:
        print("\nNo shapes yet.")
        return
    # ISP: only shapes that implement HasPerimeter can be summed
    with_perimeter = [s for _, s in shapes if isinstance(s, HasPerimeter)]
    total = PerimeterCalculator().total_perimeter(with_perimeter)
    print(f"\nTotal perimeter: {total:.2f}"
          f"  ({len(with_perimeter)} of {len(shapes)} shapes support perimeter)")


# Print both the total area and the total perimeter.
def show_total_both(shapes):
    show_total_area(shapes)
    if shapes:
        show_total_perimeter(shapes)


# Main menu loop: show options, run the chosen action, repeat until Exit.
def run():
    shapes = []  # list of (name, shape object) added by the user
    while True:
        print("\n=== Shape Calculator ===")
        print("1. Add shape\n2. List shapes\n3. Total area\n4. Total perimeter\n"
              "5. Total area and perimeter\n6. Clear shapes\n0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_shape(shapes)
        elif choice == "2":
            list_shapes(shapes)
        elif choice == "3":
            show_total_area(shapes)
        elif choice == "4":
            show_total_perimeter(shapes)
        elif choice == "5":
            show_total_both(shapes)
        elif choice == "6":
            shapes.clear()
            print("Cleared.")
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")
