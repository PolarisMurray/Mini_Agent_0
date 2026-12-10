---
name: debugging
description: Use when something is broken - an error, a traceback, a failing test, or wrong output - and the task is to find the cause and fix it.
---

# Debugging: reproduce, locate, fix, verify

Fix the cause, not the symptom. Never claim a fix works until you have run it.

## Steps
1. **Reproduce.** Run the failing command or test with bash and read the full output.
   If you cannot reproduce it, say so and ask how it was triggered.
2. **Read the error from the bottom up.** The last line says what failed;
   the deepest frame inside this project (not a library) is usually where to look.
3. **Locate.** Open that file around the reported line. Search for related code with
   `grep -rn "<name>" .`. Form one hypothesis about the cause.
4. **Check the hypothesis** before editing: print a value, run a smaller case,
   or read the caller. If it is wrong, form the next one; do not stack guesses.
5. **Fix** with the smallest change that removes the cause (`edit_file`).
6. **Verify.** Re-run the exact command from step 1, then any nearby tests.
7. **Report:** cause, the change, and how you verified it.

## Rules
- Do not delete or weaken a failing test or assertion to make it pass.
- Do not wrap code in a broad `try/except` to hide an error.
- Commands time out after 30 seconds and have no network. If a package is missing,
  tell the user instead of trying to install it.

## More (load only when needed)
- Common Python errors and what they usually mean → `load_skill("debugging", "reference/python-errors.md")`
