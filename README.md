*This project has been created as part of the curriculum by mamatter.*

# Data Quest

**Mastering Python Collections**

## Description

Data Quest is a Python project (version 3.1). It builds on the previous
projects (*Growing Code*, *Code Cultivation*, and *Garden Guardian*). The goal
is to learn the main Python collections and data structures by building
small tools for a game analytics platform.

The project is made of seven exercises (0 to 6). Each exercise introduces a
new data type: lists, tuples, sets, dictionaries, generators, and
comprehensions. The programs must handle errors gracefully and must not
crash.

## Requirements

- Python 3.10 or higher
- `flake8` (code style linter)
- `mypy` (static type checker, required for all exercises)

Install the tools with:

```bash
pip install flake8 mypy
```

## Project Structure

```
.
├── README.md
├── ex0/
│   └── ft_command_quest.py
├── ex1/
│   └── ft_score_analytics.py
├── ex2/
│   └── ft_coordinate_system.py
├── ex3/
│   └── ft_achievement_tracker.py
├── ex4/
│   └── ft_inventory_system.py
├── ex5/
│   └── ft_data_stream.py
└── ex6/
    └── ft_data_alchemist.py
```

## Exercises Overview

| Ex. | File | Concept Practiced | Authorized |
|-----|------|-------------------|------------|
| 0 | `ft_command_quest.py` | Lists, command-line arguments (`sys.argv`) | `import sys`, `sys.argv`, `len()`, `print()` |
| 1 | `ft_score_analytics.py` | Lists, input cleaning with `try` / `except`, basic statistics | `import sys`, `sys.argv`, `len()`, `sum()`, `max()`, `min()`, `print()` |
| 2 | `ft_coordinate_system.py` | Tuples, 3D coordinates, distance calculation, input retry | `import math`, `math.sqrt()`, `input()`, `round()`, `print()` |
| 3 | `ft_achievement_tracker.py` | Sets: union, intersection, difference, random data | `len()`, `print()`, `import random`, `random.*`, `set()`, `set.union()`, `set.intersection()`, `set.difference()` |
| 4 | `ft_inventory_system.py` | Dictionaries, parsing `name:quantity` arguments, percentages | `import sys`, `sys.argv`, `len()`, `print()`, `sum()`, `list()`, `round()`, `dict.keys()`, `dict.values()`, `dict.update()` |
| 5 | `ft_data_stream.py` | Generators (`yield`), endless streams, `next()` | `next()`, `range()`, `len()`, `print()`, `import typing`, `typing.Generator`, `import random`, `random.*` |
| 6 | `ft_data_alchemist.py` | List and dictionary comprehensions | `import random`, `random.*`, `print()`, `len()`, `sum()`, `round()` |

## Usage

Run each exercise from its own directory. Some exercises need command-line
arguments. For example:

```bash
cd ex0
python3 ft_command_quest.py hello world 42
```

```bash
cd ex1
python3 ft_score_analytics.py 1500 2300 1800
```

```bash
cd ex4
python3 ft_inventory_system.py sword:1 potion:5 shield:2
```

Exercises 2, 3, 5, and 6 do not need arguments:

```bash
python3 ft_coordinate_system.py
```

## Coding Standards

- Python 3.10+ only.
- The code must respect the `flake8` standards.
- All functions and methods must have type hints, checked with `mypy`.
- Each exercise is in its own file and its own directory.
- Handle exceptions gracefully. The programs must not crash.
- No file input/output is allowed. All data is handled in memory or through
  command-line arguments.
- Show basic operations and advanced techniques for each data structure.
- Each comprehension must be on one line, unless it is too long.

## Checking Your Work

Run the linter on all files:

```bash
flake8 .
```

Run the type checker on all files:

```bash
mypy --strict .
```

## Resources

- [Python tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python built-in types](https://docs.python.org/3/library/stdtypes.html)
- [Python `sys` module](https://docs.python.org/3/library/sys.html)
- [Python `math` module](https://docs.python.org/3/library/math.html)
- [Python `random` module](https://docs.python.org/3/library/random.html)
- [Python generators (`yield`)](https://docs.python.org/3/reference/expressions.html#yield-expressions)
- [Python comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [Python `typing.Generator`](https://docs.python.org/3/library/typing.html#typing.Generator)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 484 – Type Hints](https://peps.python.org/pep-0484/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI was used as a learning assistant only, for explanations and examples of
concepts. All code was written, tested, and reviewed by the author, who is
able to explain every line during the evaluation.

## Author

`[Matteomttr](github.com/Matteomttr)` – `mamatter`
