# Shape Area Calculator (SOLID Principles)

A small Python project that totals the area of a list of shapes, built to show
**SRP**, **OCP** and **ISP**.

## Requirements
Python 3.9+ (no external packages).

## Run the terminal app
```
cd shape_calculator
python main.py
```
Menu: 1 Add shape, 2 List shapes, 3 Total area, 4 Total perimeter, 5 Total area and perimeter, 6 Clear, 0 Exit.
Sample session: add Rectangle 4x5, Circle r=3, Ellipse 2,3, then choose 5 to see both totals.
Ellipse has no perimeter, so it is counted in the area total only.

## Run the fixed demo
```
python demo.py
```
Expected output:
```
Total area: 73.12
Total perimeter: 48.85
```

## Folder structure
```
shape_calculator/
├── main.py                      # starts the terminal app
├── demo.py                      # fixed demo (no input needed)
├── app/
│   └── terminal_app.py          # menu: add shapes, list, totals
├── interfaces/                  # small, focused contracts (ISP)
│   ├── has_area.py
│   └── has_perimeter.py
├── shapes/                      # original shapes
│   ├── rectangle.py
│   └── circle.py
├── extensions/                  # shapes added later (OCP demo)
│   ├── rhombus.py
│   └── ellipse.py
├── calculators/                 # totals; know nothing about concrete shapes
│   ├── area_calculator.py
│   └── perimeter_calculator.py
├── README.md
└── DESIGN.md                    # design decisions
```

## How to add a new shape
1. Create a file in `extensions/`, e.g. `square.py`.
2. Inherit `HasArea` (and `HasPerimeter` if it needs one) and implement the methods.
3. Add it to `extensions/__init__.py`, and add one line to `SHAPE_MENU` in `app/terminal_app.py` (and `demo.py` if you want it there).

No existing shape, interface or calculator is edited.

See `DESIGN.md` for where each principle is applied.
