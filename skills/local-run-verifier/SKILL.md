---
name: local-run-verifier
description: Verify that a local codebase can still build, lint, or pass lightweight framework health checks after changes. Use when an agent has edited code and needs a reproducible local verification pass, especially in split frontend/backend projects such as Django plus Vite/React apps.
---

# Local Run Verifier

Run the smallest trustworthy verification set first, then expand only if needed.

## Workflow

1. Identify the project shape.
   - Look for package manifests, Python requirements files, framework entry points, and existing verification notes.
2. Choose the cheapest meaningful checks.
   - For Vite/React: prefer `npm run build`, then `npm run lint` if configured and likely to be useful.
   - For Django: prefer import/config checks and `manage.py check` before heavier test runs.
3. Execute checks from the correct subdirectories.
4. Capture failures with the exact command, concise error summary, and affected files.
5. Report coverage gaps.
   - Say what you did not run and why.

## Default verification order

1. Read `references/verification-playbook.md`.
2. If the repo matches the FSS helpdesk shape, run `scripts/fss_verify.sh <repo-root>`.
3. If that script does not fit, adapt the same sequence manually.

## Reporting format

- **Verified**: commands that passed.
- **Failed**: commands that failed, with 1-3 line summary.
- **Not run**: checks skipped because of time, missing dependencies, or environment limits.
- **Confidence**: high, medium, or low based on actual coverage.

## Safety rules

- Do not install packages unless explicitly asked.
- Do not run destructive commands.
- Prefer deterministic, non-interactive commands.
- If the environment is obviously incomplete, stop after proving the gap.
