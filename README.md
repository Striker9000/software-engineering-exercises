# Software Engineering Exercises

Three short Python exercises on refactoring, unit testing, and code quality.
Each one takes a small piece of a chatbot's knowledge-pack search (match a
user's question to the best stored answer) and works on it: clean up messy
code without changing behavior, cover it with unit tests, and review and fix
quality problems.

## Course context

CSC318 Software Engineering Principles, Modules 3, 4, and 5.

## What's inside

| Folder | Topic | Files |
|---|---|---|
| `module3-refactoring/` | Refactoring | `starter_messy.py` (before), `refactored_clean.py` (after), `test_behavior.py` (checks both versions return the same replies) |
| `module4-unit-testing/` | Unit testing | `hydra_pack.py` (module under test), `test_hydra_pack.py` (9 pytest tests, normal and edge cases) |
| `module5-code-quality/` | Code quality review | `original.py` (before), `refactored.py` (after), `pack.json` (sample data), `SUMMARY.md` (the written review: issues found, changes made, reflection) |

## How to run

Needs Python 3 and pytest.

```
pip install pytest
python -m pytest -v
```

Run that from the repo root. It collects the tests in Modules 3 and 4
(10 tests). The Module 3 test writes a `history.json` log in the current
folder, which is ignored by git.

To see the Module 5 search output:

```
cd module5-code-quality
python original.py
python refactored.py
```

Both print the same ranked results.

## Author

Tyshaun Moore

## License

MIT. See `LICENSE`.
