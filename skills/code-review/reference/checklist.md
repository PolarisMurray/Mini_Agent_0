# Review checklist

## Correctness
- Every branch handles `None`, empty collections, zero, and negative numbers.
- Loop bounds and slices: first and last element included as intended.
- Return value used by every caller; no path that silently returns `None`.
- Exceptions: caught narrowly, not swallowed, error message says what failed.
- A changed function signature: every caller updated (`grep -rn`).

## Security
- User or model input never reaches `shell=True`, `eval`, `exec`, or SQL strings unescaped.
- File paths are resolved and checked against an allowed root (no `../` escape).
- No secrets in code, logs, error messages, or tool output.

## Resources and state
- Files, sockets, subprocesses closed (`with` blocks).
- No mutable default arguments (`def f(x=[])`).
- Module-level state that tests or concurrent calls could share.

## Python specifics
- Side effects at import time (network calls, `print`, reading env and raising).
- `is` used only for `None`/singletons; `==` for values.
- Unused imports and variables.

## Tests
- New behavior has a test; a bug fix has a test that failed before the fix.
