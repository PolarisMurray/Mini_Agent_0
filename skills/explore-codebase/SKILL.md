---
name: explore-codebase
description: Use when the user asks to explain, summarize, or find something in a project you have not read yet, or before changing code you do not understand.
---

# Exploring an unfamiliar codebase

Goal: build an accurate map quickly, then answer from what you read, not from guesses.

## Steps
1. **Layout.** `glob("**/*")` is often too big; start with `glob("*")`, then the source folder,
   e.g. `glob("src/**/*.py")`. Skip `.venv/`, `node_modules/`, `__pycache__/`, build output.
2. **Purpose.** Read `README*`, then the project file (`pyproject.toml`, `package.json`,
   `Cargo.toml`, ...) for the name, dependencies and entry points.
3. **Entry point.** Find where execution starts (`main`, `__main__`, `[project.scripts]`,
   `"bin"`) and read it first.
4. **Follow the imports** outward from the entry point. Use bash to search:
   `grep -rn "def name\|class Name" src/` and `grep -rn "import x" src/`.
5. **Read with a limit.** For long files, `read_file(path, limit=200)` first; read more only if needed.

## Answering
- Name the files you looked at, as `path:line` where it helps.
- Say what you did NOT read if it could change the answer.
- If two parts of the code disagree (e.g. README vs code), trust the code and point it out.

## Rules
- Do not edit anything while exploring.
- Do not guess what a function does from its name when you can open it.
