# Design Document

## 1. Goal
Compute the total area of a collection of shapes, such that:
- each shape calculates its own area (SRP),
- new shapes can be added without changing existing code (OCP),
- interfaces are small and focused (ISP).

## 2. Structure
```
        HasArea            HasPerimeter           <- interfaces/
           ^  ^                 ^  ^
           |  |                 |  |
   Rectangle, Circle, Rhombus  |  |              <- both capabilities
   Ellipse (HasArea only)       |  |
           ^                    ^
    AreaCalculator      PerimeterCalculator       <- calculators/
```
Calculators depend on the interfaces, never on concrete shapes.

## 3. Principles

### SRP - Single Responsibility
| Class / interface | Single responsibility |
|---|---|
| `HasArea` | Contract for computing an area |
| `HasPerimeter` | Contract for computing a perimeter |
| `Rectangle`, `Circle`, ... | Geometry of one specific shape |
| `AreaCalculator` | Adding up areas |
| `PerimeterCalculator` | Adding up perimeters |

Summing logic and shape geometry are in different classes, so each changes
for a different reason.

*Design note:* a shape holds both `area()` and `perimeter()`. This is treated as
one responsibility - "the geometry of that shape". A stricter reading would
move perimeter into a separate class per shape. That is a valid alternative but
adds a class per shape, so it was not used to keep the solution simple.

### OCP - Open/Closed
`Rhombus` and `Ellipse` live in `extensions/` and were added as new files.
`interfaces/`, `shapes/` and `calculators/` were not modified. The calculators
work with them automatically because they only rely on `HasArea` /
`HasPerimeter`.

### ISP - Interface Segregation
Area and perimeter are two separate interfaces. A class implements only what it
supports:
- `Rectangle`, `Circle`, `Rhombus` -> `HasArea` + `HasPerimeter`
- `Ellipse` -> `HasArea` only (no empty or fake `perimeter()`)

`PerimeterCalculator` accepts only `HasPerimeter` objects, so an `Ellipse`
cannot be passed to it by design.

## 4. Extension example
To add `Square`: create `extensions/square.py` with `class Square(HasArea, HasPerimeter)`,
export it in `extensions/__init__.py`, and add one line to `SHAPE_MENU` in
`app/terminal_app.py` (client code). Nothing else changes.

## 5. Terminal app
`app/terminal_app.py` is client code. It keeps a list of shapes, uses
`AreaCalculator` / `PerimeterCalculator` for totals, and checks
`isinstance(shape, HasPerimeter)` so shapes without a perimeter (Ellipse) are
shown as "not supported" instead of failing. The shape menu is a small table
(`SHAPE_MENU`); listing a new shape there is the only app change needed. The core
modules (`interfaces/`, `shapes/`, `calculators/`) are untouched.

## 6. Limitations
- Inputs are not validated beyond the app checking for positive numbers.
- The app and `demo.py` filter shapes with `isinstance(s, HasPerimeter)`; this is client
  code, not part of the closed modules.
