<div align="center">

# ⚙️ Tiny Interpreter

**Runs a tiny made-up language, to show what happens between source code and output.**

<a href="https://github.com/fifthdivisionghost/tiny-interpreter/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/tiny-interpreter/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-2dd4bf?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-2dd4bf?style=flat-square">

<img src="assets/demo.svg" alt="Tiny Interpreter running in a terminal">

</div>

## ✨ Features

- Nine instructions, including variables, arithmetic, labels and jumps
- Syntax errors are caught before anything runs, runtime errors while it runs
- Every error names its line, and infinite loops are stopped

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/tiny-interpreter.git
cd tiny-interpreter
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

Type `factorial.tiny` when it asks for a program file, or write your own.

## 📜 The language

| Instruction | What it does |
| --- | --- |
| `set x 5` | Give `x` a value |
| `add x 2`, `sub x 2`, `mul x 2`, `div x 2` | Change `x` in place (`div` rounds down) |
| `print x y` | Show one or more values |
| `label again` | Name a place in the program |
| `goto again` | Jump to a label |
| `if x < 6 goto again` | Jump only when the test is true (`<`, `>` or `==`) |

Values are whole numbers or variable names. Anything after `#` is a comment.

## 🧩 Python concepts used

`How programs run` · `Syntax and runtime errors` · `Dictionaries as memory` · `String splitting` · `Custom exceptions`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`factorial.tiny`](factorial.tiny) | A sample program |
| [`interpreter.py`](interpreter.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Prompts and printing |
| [`test_interpreter.py`](test_interpreter.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
