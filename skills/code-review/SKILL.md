---
name: code-review
description: Use when asked to review, check, or audit code, a file, or recent changes for bugs and problems.
---

# Reviewing code

Find real problems a maintainer would want fixed. A short list of true bugs
beats a long list of style opinions.

## Steps
1. **Scope.** Work out what to review: named files, or recent changes
   (`git diff`, `git diff --staged`, `git log -p -1` are read-only and allowed).
2. **Understand intent.** Read enough surrounding code to know what the change
   is supposed to do. Review against that, not against your own preferences.
3. **Look for bugs first**: wrong logic, unhandled `None`/empty input, off-by-one,
   wrong error handling, resource leaks, broken callers of a changed function.
   Search callers with `grep -rn "<function>(" .`.
4. **Then risks**: security (paths, shell commands, secrets), data loss, concurrency.
5. **Then maintainability**, only if it matters: duplication, dead code, misleading names.
6. **Confirm** each finding by reading the code again, or by running a small check.
   Drop anything you cannot back up.

## Output format
One item per finding, most severe first:

```
[bug|risk|cleanup] path:line - what is wrong
  why it matters: concrete input -> wrong result
  fix: one-line suggestion
```

End with one sentence on the overall state. If nothing is wrong, say so.

## Rules
- Review only; do not edit files unless the user asks for fixes.
- Do not report formatting or naming nits unless asked.

## More (load only when needed)
- Full checklist by category → `load_skill("code-review", "reference/checklist.md")`
