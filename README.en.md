<div align="center">

# Python Bug Fixing · Debugging exercises

**Six Python functions with real, common bugs, a test suite to catch them and commented solutions explaining every fix.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Solutions](https://img.shields.io/badge/solutions-22%2F22%20tests-2EA043?style=flat-square)
[![MIT License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

[🇧🇷 Português](README.md) · 🇺🇸 English

</div>

## The problem

Debugging is one of the most used skills in day-to-day development and one of the least practiced. Tutorials teach
how to write new code; almost none teach how to read code that *looks* right, runs without syntax errors and still
returns the wrong result, hangs or blows the stack. The bugs that show up most often in real Python code (off-by-one,
mutable default arguments, missing base cases, infinite loops) are exactly the ones that slip past a quick read.

## The solution

A repository of self-contained exercises with no dependencies other than `pytest`:

- **`buggy/`:** six functions with the correct spec in the docstring and a real bug in the implementation. Each file runs on its own and shows the bug happening.
- **`tests/`:** a 22-test suite that exposes the bugs. Functions that loop forever **do not hang the suite**: each suspicious call runs with a time limit and the test fails with a "likely an infinite loop" message.
- **`solutions/`:** the fixed versions, each with a comment explaining exactly what was wrong and why the fix works.

| # | File | Bug category |
|---|------|---------------|
| 1 | `ex1_sum_range.py` | Off-by-one error (`range()` excludes the end) |
| 2 | `ex2_add_item.py` | Mutable default argument pitfall |
| 3 | `ex3_is_valid_price.py` | Missing return path / `==` vs `is` for `None` |
| 4 | `ex4_factorial.py` | Wrong or missing recursive base case |
| 5 | `ex5_word_count.py` | `KeyError` on dict access + missing input normalization |
| 6 | `ex6_binary_search.py` | Infinite loop from incorrect boundary updates |

## Tech stack

Python 3 (standard library only in the exercises) and pytest. The test time limit uses `threading`, so it behaves the
same on Windows, macOS and Linux, with no plugins.

## Results

- **Verified solutions:** `EXERCISES=solutions pytest` passes all **22 tests**.
- **Exercises that actually exercise:** against `buggy/`, the suite finishes in a few seconds with **10 failures and 12 passes**, including the infinite-loop cases, which used to hang the run forever.
- **Six bug patterns** that show up constantly in real code, worth being able to spot on sight.

## How to use it

```bash
pip install -r requirements.txt

pytest tests/ -v                       # runs against buggy/ (expect failures)
```

1. Open each file in `buggy/`, read the docstring (it states the intended behavior and gives examples) and fix the bug in place, without changing the function's signature.
2. Re-run `pytest tests/ -v` until everything passes.
3. Compare your fix with `solutions/`.

To check the reference solutions:

```bash
EXERCISES=solutions pytest tests/ -v            # macOS/Linux
$env:EXERCISES="solutions"; pytest tests/ -v    # Windows PowerShell
```

Every file in `buggy/` can also be run directly (`python buggy/ex4_factorial.py`) to see the bug manifest: wrong
output, an exception or a hang. `ex4` and `ex6` can raise `RecursionError` or hang for certain inputs; that is the
bug, not a mistake in the exercise.

## Project structure

```
buggy/                 broken implementations (start here)
solutions/             fixed implementations + explanation of each fix
tests/test_exercises.py  pytest suite (EXERCISES=buggy|solutions)
requirements.txt       pytest
```

## License

[MIT](LICENSE).

---

<div align="center">

Made by **Roberto Belchior** · [Bit & Traço](https://any.bittracos.workers.dev)

</div>
