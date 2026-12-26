# Python modules and packages – example

A small multi-file application that demonstrates modules, a package, explicit imports,
relative imports and the `if __name__ == "__main__"` entry-point guard.

## Project structure

```text
python-modules-example/
├── main.py
└── student_tools/
    ├── __init__.py
    ├── models.py
    ├── calculations.py
    └── reports.py
```

## Responsibilities

- `student_tools/models.py` defines and validates the `Student` data model.
- `student_tools/calculations.py` contains score calculations.
- `student_tools/reports.py` formats the report using the model and calculation modules.
- `student_tools/__init__.py` marks the package and documents its purpose.
- `main.py` creates sample objects and starts the application.

## Run

Use Python 3.10 or newer. Open a terminal in this directory and run:

```bash
python main.py
```

On Windows, `py main.py` is also suitable when the Python launcher is installed.
No third-party packages are required.

## Expected output

```text
Student results:
- Anna: 92 (passed)
- Peter: 67 (passed)
- Lucia: 84 (passed)
Average: 81.0
```

The modules use one-way dependencies: `calculations` uses `models`, `reports` uses
`models` and `calculations`, and `main.py` connects the application parts. This avoids
circular imports.
