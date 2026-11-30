# Master Guide: Python `if __name__ == '__main__':` Execution Pattern

Welcome to the **Master Guide on Python Module Execution and the `if __name__ == '__main__':` Guard Pattern**. This tutorial explains how CPython sets special module attributes, why the entry point pattern is essential for reusable code, and how to write production-grade Python scripts suitable for both library imports and CLI execution.

---

## 📌 Table of Contents

1. [Overview & Executive Summary](#-overview--executive-summary)
2. [What is `__name__` in Python?](#-what-is-__name__-in-python)
3. [How CPython Assigns `__name__`](#-how-cpython-assigns-__name__)
   - [Scenario A: Executing Script Directly](#scenario-a-executing-script-directly)
   - [Scenario B: Importing Script as Module](#scenario-b-importing-script-as-module)
4. [Why Use `if __name__ == '__main__':`?](#-why-use-if-__name__--__main__)
5. [The Standard Pythonic Entry Point Pattern](#-the-standard-pythonic-entry-point-pattern)
6. [Preventing Unintended Side Effects on Import](#-preventing-unintended-side-effects-on-import)
7. [Unit Testing & Testability Advantages](#-unit-testing--testability-advantages)
8. [Python 2.7 to Python 3.13 Historical Evolution](#-python-27-to-python-313-historical-evolution)

---

## 🔑 Overview & Executive Summary

In Python, every source file (`.py`) is a **module**. When a Python file is processed, the CPython interpreter automatically creates and populates special attributes prefixed and suffixed with double underscores (known as **dunder** attributes), such as `__name__`, `__file__`, and `__doc__`.

The statement:

```python
if __name__ == "__main__":
    main()
```

acts as a **code execution guard**. It ensures that code inside the block executes **only when the file is run directly as a script**, but **is skipped when the file is imported into another module**.

---

## 🔍 What is `__name__` in Python?

`__name__` is a built-in string variable managed automatically by the Python runtime. It holds the namespace identifier of the current module.

```python
# Save as check_name.py
print(f"The value of __name__ is: '{__name__}'")
```

- When run directly: `python3 check_name.py` $\rightarrow$ Output: `The value of __name__ is: '__main__'`
- When imported: `import check_name` $\rightarrow$ Output: `The value of __name__ is: 'check_name'`

---

## ⚙️ How CPython Assigns `__name__`

### Scenario A: Executing Script Directly
When you invoke a script from the terminal using `python3 script.py`, CPython reads the file and sets its top-level `__name__` attribute to `"__main__"`.

```text
Terminal Command: python3 sequence_unpacking.py
┌──────────────────────────────────────────────────┐
│ CPython Execution Environment                    │
│   __name__ = "__main__"                          │
│   if __name__ == "__main__": True -> Run main()  │
└──────────────────────────────────────────────────┘
```

### Scenario B: Importing Script as Module
When another file executes `import sequence_unpacking`, CPython assigns `__name__` the actual module name `"sequence_unpacking"`.

```text
Terminal Command: python3 test_unpacking.py
┌──────────────────────────────────────────────────┐
│ CPython Execution Environment                    │
│   import sequence_unpacking                      │
│   sequence_unpacking.__name__ = "sequence_unpacking"
│   if __name__ == "__main__": False -> Skip main()│
└──────────────────────────────────────────────────┘
```

---

## 🚀 Why Use `if __name__ == '__main__':`?

Without the `__name__` guard, executing top-level code (such as `print()`, network requests, or database writes) causes that code to run **immediately whenever the file is imported elsewhere**.

### Bad Example (No Entry Point Guard):
```python
# math_utils.py (BAD PRACTICE)
def add(a, b):
    return a + b

# Top-level code executed on import!
print("Result:", add(5, 10))
```

If another script executes `import math_utils`, the `print("Result:", 15)` line automatically fires, creating unintended side effects.

### Good Example (With Entry Point Guard):
```python
# math_utils.py (GOOD PRACTICE)
import sys

def add(a, b: float) -> float:
    """Return sum of two numbers."""
    return a + b

def main(argv: list[str] | None = None) -> int:
    """CLI entry point for math_utils."""
    print("Result:", add(5, 10))
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

Now, importing `math_utils` makes `add()` available without executing `main()`.

---

## 🛠️ The Standard Pythonic Entry Point Pattern

Modern Python best practice follows the standard `main(argv)` entry point pattern:

```python
import sys
from typing import List, Optional

def process_data(items: List[str]) -> List[str]:
    """Core domain logic function."""
    return [item.upper() for item in items]

def main(argv: Optional[List[str]] = None) -> int:
    """CLI entry point processing command-line arguments.

    Args:
        argv (Optional[List[str]]): Command line arguments.

    Returns:
        int: Process exit code (0 for success, non-zero for error).
    """
    args = argv if argv is not None else sys.argv[1:]
    processed = process_data(args if args else ["default", "demo"])
    print("Processed Output:", processed)
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

---

## 🧪 Unit Testing & Testability Advantages

Using `if __name__ == '__main__':` decoupling enables clean automated unit testing:

1. **Isolation**: Tests can import utility functions (`from math_utils import add`) without triggering CLI argument parsing or printing to stdout.
2. **Deterministic Execution**: Test runners like `unittest` and `pytest` import modules safely.
3. **CLI Testing**: The `main(argv)` function can be directly invoked by unit tests passing mock argument arrays:

```python
import unittest
from math_utils import main

class TestCLIEntryPoint(unittest.TestCase):
    def test_main_cli(self):
        exit_code = main(["--test"])
        self.assertEqual(exit_code, 0)
```

---

## ⚡ Python 2.7 to Python 3.13 Historical Evolution

| Feature / Version | Execution & Import Semantics | Best Practice Evolution |
| :--- | :--- | :--- |
| **Python 2.7** | Standard `__name__ == '__main__'` guard established. | Used `sys.exit(main())` for returning exit codes to shell. |
| **Python 3.0** | Module system reorganized; relative imports enforced. | Absolute imports required; `__name__` behavior unchanged. |
| **Python 3.5** | Module execution via `python3 -m module_name`. | Running packages with `__main__.py` entry point files. |
| **Python 3.8** | Positional-only `main(argv, /)` support. | Explicit CLI argument parsing with `argparse`. |
| **Python 3.10**| Pattern matching in `main()` CLI dispatch. | `match argv[1:]:` dispatching CLI subcommands cleanly. |
| **Python 3.12**| `type` statements & strict type hinting in CLI modules. | Type annotations `argv: list[str] | None` for CLI entry points. |
| **Python 3.13**| Free-threaded execution of imported modules. | Thread-safe top-level module initialization without GIL lock contention. |
