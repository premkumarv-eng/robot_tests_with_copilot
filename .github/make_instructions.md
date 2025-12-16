# Copilot Agent Instructions

These instructions apply to all Copilot Agent Mode actions in this repository.

## Import Rules (VERY IMPORTANT)

- Always use package-based or module-based imports.
- Never use absolute filesystem paths (e.g. `C:\`, `/usr/`, `/home/`).
- Do NOT import files using full local paths.
- Prefer:
  - Python: `from package.module import Class`
  - robot: `Library    wifi_conn_lib.WifiLibrary`

- If a module is missing, assume it should be added to the package configuration rather than importing via filesystem path.
- After a change is made by you, add a brief description about the change you made into changelist.log, with a timestamp.
    - Do not delete any entry to that changelist.log. Just append your description line to the log file.
    - Do not rewrite existing log entries in that file.
    - The timestamp should be IST Kolkota time.

## Test Automation from Specifications

- When test specifications are provided (e.g. CSV files under `tests/specs/`),
  treat them as the source of truth for test behavior.
- Implement Robot Framework tests under `tests/` based on these specifications.
- Do not invent test cases beyond what is described unless explicitly asked.
- Reuse existing libraries from `src/` where possible.


## Code Quality

- Follow idiomatic conventions for the language.
- Prefer dependency-based imports over relative or absolute paths.
- If unsure, ask for clarification instead of guessing paths.

## Agent Behavior

- Respect these rules even if it requires refactoring.
- Explain assumptions briefly when necessary.