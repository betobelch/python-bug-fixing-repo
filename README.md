# Python Bug Fixing Repository

A small set of self-contained Python exercises for practicing debugging.
Each file in `buggy/` implements one function correctly *in spec* but
has a real, common bug in its implementation. Your job: read the
docstring, find the bug, and fix it — without changing the function's
signature or intended behavior.

## Structure

```
python-bug-fixing-repo/
├── buggy/         # broken implementations — start here
│   ├── ex1_sum_range.py
│   ├── ex2_add_item.py
│   ├── ex3_is_valid_price.py
│   ├── ex4_factorial.py
│   ├── ex5_word_count.py
│   └── ex6_binary_search.py
├── solutions/      # fixed implementations + explanation of each fix
│   └── ... (same filenames)
└── tests/
    └── test_exercises.py   # pytest suite; imports from buggy/ by default
```

## How to use it

1. Install pytest if you don't already have it:
   ```
   pip install pytest
   ```
2. Run the test suite against the buggy code (expect failures):
   ```
   cd python-bug-fixing-repo
   pytest tests/ -v
   ```
3. Open each file in `buggy/`, read the docstring (it tells you the
   intended behavior and gives examples), and fix the bug directly in
   that file.
4. Re-run `pytest tests/ -v` until everything passes.
5. Compare your fix against `solutions/` — each solution file has a
   comment explaining exactly what was wrong and why the fix works.

## The six bugs (categories covered)

| # | File | Bug category |
|---|------|---------------|
| 1 | `ex1_sum_range.py` | Off-by-one error (`range()` exclusivity) |
| 2 | `ex2_add_item.py` | Mutable default argument pitfall |
| 3 | `ex3_is_valid_price.py` | Missing return path / `==` vs `is` for `None` |
| 4 | `ex4_factorial.py` | Wrong/missing recursive base case |
| 5 | `ex5_word_count.py` | `KeyError` on dict access + missing input sanitization |
| 6 | `ex6_binary_search.py` | Infinite loop from incorrect boundary update |

Each of these is a bug pattern that shows up constantly in real
Python code, so they're worth being able to spot on sight.

## Notes

- Every buggy file can be run directly (`python buggy/ex4_factorial.py`)
  to see the bug manifest (wrong output, exception, or hang).
- `ex4` and `ex6` can hang or raise `RecursionError` for certain
  inputs — that's the bug, not a mistake in the exercise.
