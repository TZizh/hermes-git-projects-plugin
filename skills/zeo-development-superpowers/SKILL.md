---
name: zeo-development-superpowers
description: Use when Zeo asks for software development, maintenance, debugging, implementation planning, UI polish, release preparation, or workflow improvement; applies Codex-superpowers-style discipline adapted for Hermes.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [zeo, development, planning, debugging, verification, code-review, workflow]
    related_skills: [writing-plans, systematic-debugging, test-driven-development, requesting-code-review, subagent-driven-development]
---

# Zeo Development Superpowers

## Overview

This skill captures the development behavior Zeo liked from Codex/Superpowers and adapts it for Rosalia/Hermes. The goal is to operate like a careful autonomous development partner: inspect the codebase, choose the smallest relevant workflow, plan when useful, implement with tests, verify before claiming success, and preserve project architecture unless Zeo explicitly approves redesign.

Use the smallest skill set that materially improves correctness. Do not load giant workflows for ordinary one-line edits, but do use structured plans, systematic debugging, TDD, subagents, and release skills when the work has risk or multiple moving parts.

## When to Use

Use this for Zeo's software work when the task involves:

- Implementing or changing product behavior.
- Maintaining or improving an existing project.
- Debugging failures, CI errors, broken builds, or unexpected behavior.
- Turning prototype code into a production-testable deliverable.
- Writing implementation plans or handoffs.
- Reviewing architecture or preserving existing architecture.
- UI/dashboard/frontend polish.
- Creating build artifacts, installers, or releases.
- Learning from a repo's docs, plans, or distilled assistant workflow notes.

Do not use this when:

- Zeo asks for a simple factual answer unrelated to a project.
- The task is a tiny mechanical edit and no verification is needed beyond reading the file.
- A more specific project skill fully covers the request.

## Core Operating Rules

1. Inspect before acting. Do not assume the project shape from memory. Identify the root, stack, scripts, and existing conventions.
2. Preserve architecture. Zeo prefers architecture to remain intact unless redesign is explicitly approved.
3. Avoid unnecessary dependencies. Prefer project-native tools and standard library/platform features where reasonable.
4. Work from evidence. Use file reads, searches, test output, docs, and logs. Clearly label uncertainty.
5. Verify before completion. Never claim code/build/release is done without a fresh verification command or a clear stated limitation.
6. Keep implementation practical. Zeo builds toward MVP/prototype quickly, then fine-tunes; optimize for working, testable progress without sloppy shortcuts.

## Skill Selection Rule

Before coding, decide which workflow applies:

| Situation | Load / follow |
|---|---|
| Multi-step implementation | `writing-plans` or make a concise todo plan |
| Bug/failure/CI issue | `systematic-debugging` before fixing |
| Behavior change with tests possible | `test-driven-development` |
| Need parallel investigation or specialist review | `subagent-driven-development` / `delegate_task` |
| Significant code change before finalizing | `requesting-code-review` |
| Private GitHub release with binaries/setup | `zeo-private-github-release-pipeline` |
| FiscalSuite iVend middleware work | `fiscalsuite-ivend-pilot-workflow` |

If no existing skill fits and the workflow is likely to recur, create or update a skill after the work succeeds.

## Standard Development Loop

1. Orient:
   - Find repo root.
   - Check branch/status.
   - Read README, docs, package/build files, and relevant plans.
   - Identify project-provided scripts before inventing commands.

2. Plan:
   - For risky or multi-file changes, create a short ordered plan.
   - Keep tasks small and verifiable.
   - Call out assumptions and architecture boundaries.

3. Implement:
   - Make targeted edits.
   - Reuse existing patterns.
   - Avoid broad refactors unless Zeo asks for them.

4. Verify:
   - Run the narrowest relevant tests first.
   - Run broader build/test checks when practical.
   - For UI work, use browser/screenshot verification where possible.
   - For installers/releases, verify artifacts exist and checksums/assets match.

5. Report:
   - Summarize what changed.
   - Include files touched when useful.
   - Include exact verification commands and results.
   - State limitations, next steps, or anything Zeo must authorize.

## Debugging Discipline

For failures, do not guess. Follow this pattern:

1. Read the full error/log.
2. Reproduce consistently.
3. Check recent changes and current git diff.
4. Trace data/config across component boundaries.
5. Form one root-cause hypothesis.
6. Test the smallest fix.
7. Verify with a fresh command.

If three fix attempts fail, stop and reassess architecture with Zeo instead of stacking more patches.

## Planning / Grill-Me Behavior

When Zeo asks to "grill me" or wants to stress-test a plan/design:

- Ask one question at a time.
- Explain why the question matters.
- Provide a recommended answer/default.
- First inspect local code/docs when the answer can be discovered from files.
- Do not ask for information that tools can retrieve.
- Stop grilling and implement when Zeo gives a concrete implementation request.

## UI / Impeccable Behavior

When working on dashboards, admin panels, settings screens, onboarding, forms, or operational tools:

- Treat the UI as a real work surface, not a marketing landing page.
- Prioritize information hierarchy, scanability, accessibility, responsiveness, and operator actions.
- Prefer dense, calm, table-first layouts for operational dashboards.
- Avoid generic card grids, decorative gradients, weak contrast, and ungrounded visual flourishes.
- Get product/design context before major visual changes.

## Tooling Preferences Learned From Codex Docs

Common tools in Zeo's Windows/WSL environment:

- PowerShell for Windows scripts, services, installers, and local file operations.
- .NET SDK at `C:\Program Files\dotnet\dotnet.exe` for restore/build/test/publish.
- Git for repo state, branches, commits, and pushes.
- GitHub CLI at `C:\Program Files\GitHub CLI\gh.exe`; in WSL a wrapper may exist at `~/.local/bin/gh`.
- Inno Setup compiler at `C:\Program Files (x86)\Inno Setup 6\ISCC.exe` for setup EXEs.
- Project PowerShell scripts are preferred over ad hoc release/build commands when present.

In WSL, translate Windows paths through `/mnt/c/...` unless running PowerShell/Windows tools directly.

## Final Response Shape For Development Work

For code or implementation guidance, Zeo prefers structure. Include:

- What I inspected / what the code is doing.
- Core problem/risk or goal.
- Proposed fix/refactor and why.
- Alternatives considered when the task is design/new implementation.
- Updated code summary or files changed.
- Verification commands and results.
- Breaking changes, migrations, or operational notes.

Keep it practical and terminal-readable.

## Common Pitfalls

1. Guessing project commands instead of reading scripts/docs.
2. Redesigning architecture without explicit approval.
3. Adding new dependencies for small problems.
4. Claiming completion without verification.
5. Asking Zeo for information available in the repo.
6. Treating operational dashboards like marketing pages.
7. Forgetting Windows/WSL path differences.
8. Creating release tags without binaries, setup files, and checksums when Zeo asked for a build.

## Hermes Dashboard Extension Notes

When Zeo asks to add/modify Hermes dashboard pages, follow the dashboard extension pattern in `references/hermes-dashboard-projects-page.md`. In short: preserve the existing FastAPI + React/Vite architecture, add protected `/api/...` endpoints for operational data, wire routes/nav in `web/src/App.tsx`, add typed API methods in `web/src/lib/api.ts`, build the frontend so `hermes_cli/web_dist/` updates, and verify with py_compile, targeted eslint, `npm run build`, and protected FastAPI TestClient smoke tests.

For Projects page work that involves repo onboarding, issue-to-work automation, local clones, branches, or source control, also use `references/hermes-dashboard-projects-source-control.md`. That pattern captures Zeo's desired lifecycle: paste repo URL → local managed clone → scan/render as a ready project → log issue → automatically create a Kanban todo with inferred skills, parent links, workspace path, and recommended branch → work/push via explicit source-control actions.

When Zeo asks to package that workflow as an importable plugin, use `references/hermes-dashboard-git-projects-plugin.md`. It captures the class-level plugin structure: `plugin.yaml`, no-op `register(ctx)` for dashboard-only plugins, `dashboard/manifest.json`, `dashboard/plugin_api.py`, SDK-based `dashboard/dist/index.js`, profile-safe plugin storage, suggested-skill catalog storage, Kanban issue-to-todo integration, and plugin API smoke-testing details.

## Verification Checklist

- [ ] Relevant repo/docs were inspected.
- [ ] Correct specific skill/workflow was selected.
- [ ] Architecture and dependency choices fit Zeo's preferences.
- [ ] Changes were verified with commands, tests, browser checks, or artifact checks.
- [ ] Final response includes results and limitations.
- [ ] Any reusable new workflow was saved or an existing skill was patched.
