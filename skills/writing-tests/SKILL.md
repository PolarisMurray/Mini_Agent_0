---
name: writing-tests
description: Use when asked to add, write, or run tests, or to check that code works with tests.
---

# Writing and running tests

## Steps
1. **Find the existing setup.** Look for `tests/`, `test_*.py`, `*_test.py`, and test config
   in `pyproject.toml`, `pytest.ini`, or `setup.cfg`. Follow the style already there.
2. **Pick the runner.** `python -m pytest -q` if pytest is installed
   (`python -m pytest --version`), else `python -m unittest`. Do not install anything:
   there is no network. If no runner works, tell the user.
3. **Decide what to test**: the public behavior, not private helpers. For each function:
   one normal case, the edge cases (empty, zero, boundary), and one error case.
4. **Write the test** next to the existing ones. One behavior per test, named after it:
   `test_safe_path_rejects_parent_dir`.
5. **Run it and watch it fail first** when testing a bug fix, so you know it tests the bug.
6. **Run the whole suite** at the end and report the pass/fail counts.

## Rules
- Tests must not touch the network, real API keys, or files outside a temp dir
  (`tmp_path` in pytest, `tempfile.TemporaryDirectory()` in unittest).
- Do not change the code under test just to make a test pass, unless the code is wrong.
- Keep each test fast; commands time out after 30 seconds.

## More (load only when needed)
- pytest patterns: fixtures, parametrize, monkeypatch, expected exceptions →
  `load_skill("writing-tests", "reference/pytest-patterns.md")`
