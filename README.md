*This project has been created as part of the 42 curriculum by azdursun.*

<div align="center">

# 🛡️ python02 — Garden Guardian

**Error handling in Python through smart-agriculture data pipelines: `try`, `except`, `raise`, `finally` and custom exceptions.**

![Language](https://img.shields.io/badge/language-Python%203.10%2B-3776AB?logo=python&logoColor=white)
![Linter](https://img.shields.io/badge/flake8-passing-brightgreen)
![Types](https://img.shields.io/badge/mypy-strict-blue)
![School](https://img.shields.io/badge/42-Istanbul-000000)

[Description](#-description) · [Instructions](#-instructions) · [Exercises](#-exercises) · [Resources](#-resources)

</div>

---

## 📖 Description

*Garden Guardian* is the third project of the 42 Python curriculum. Each exercise is a small component of a
smart-agriculture data pipeline that has to survive corrupted sensor data: catching errors, raising them on
purpose, handling several error types, defining a hierarchy of custom exceptions and always cleaning up
resources with `finally`.

Every file follows the same rules: Python 3.10+, `flake8` clean, `mypy --strict` clean, type hints on all
functions, and no crash or traceback during normal runs.

---

## 🚀 Instructions

```bash
git clone https://github.com/azize-devops/42_python02.git
cd 42_python02
```

Run an exercise from the repository root:

```bash
python3 ex0/ft_first_exception.py
python3 ex4/ft_finally_block.py
```

Style and typing checks:

```bash
flake8 ex*/
mypy --strict ex*/*.py
```

---

## 🧪 Exercises

| Ex | File | Concept |
| :-: | --- | --- |
| 0 | `ex0/ft_first_exception.py` | `try` / `except ValueError`: the error travels up to the caller |
| 1 | `ex1/ft_raise_exception.py` | `raise`: validating a range (0–40 °C) with built-in exceptions |
| 2 | `ex2/ft_different_errors.py` | `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `TypeError`, catching several types at once |
| 3 | `ex3/ft_custom_errors.py` | custom exception hierarchy: `GardenError` → `PlantError`, `WaterError` with default messages |
| 4 | `ex4/ft_finally_block.py` | `finally`: cleanup that always runs, even after `return` in `except` |

---

## 📚 Resources

- [Python documentation — Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python documentation — Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)
- [flake8](https://flake8.pycqa.org/) and [mypy](https://mypy.readthedocs.io/)
