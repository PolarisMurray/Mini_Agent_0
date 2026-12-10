# Common Python errors

| Error | Usual cause | First thing to check |
|---|---|---|
| `ModuleNotFoundError` | Package not installed, wrong venv, or wrong import path | `python -c "import sys; print(sys.executable)"`; is the package in `pyproject.toml`? |
| `ImportError: cannot import name` | Name renamed/moved, or a circular import | Open the module; look for two modules importing each other at top level |
| `AttributeError: 'NoneType' ...` | A function returned `None` (missing `return`, or a lookup failed) | Find where the value was assigned |
| `KeyError` | Dict key missing; often a typo or unexpected input shape | Print the dict's keys at that point |
| `TypeError: ... argument` | Wrong number/name of arguments, often after a signature change | Compare the call site with the `def` |
| `TypeError: unsupported operand` | Mixing types, e.g. `str + int`, `None + 1` | Print `type()` of both operands |
| `IndexError` | Off-by-one, or empty list | Check the length before indexing |
| `UnicodeDecodeError` | Reading a binary or non-UTF-8 file as text | Check the file type; pass `encoding=` |
| `RecursionError` | Missing or unreachable base case | Check the base case with the smallest input |
| `FileNotFoundError` | Relative path resolved from a different cwd | Print `Path(path).resolve()` |

## Test failures
- `assert a == b` failing: pytest shows both values; decide which one is wrong
  (the code or the expectation) before changing either.
- Test passes alone but fails in the suite: shared state between tests
  (module globals, files on disk, mutable default arguments).
