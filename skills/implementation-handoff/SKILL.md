---
name: implementation-handoff
description: Prepare a precise coding handoff for another agent after planning, review, or verification. Use when work must be delegated with clear scope, acceptance criteria, touched files, validation steps, and risk notes so the implementing agent can start without re-discovering context.
---

# Implementation Handoff

Turn loose analysis into an executable build brief.

## Workflow

1. Define the exact task boundary.
   - State what should change and what must stay unchanged.
2. Name the likely files and systems.
   - Include backend modules, frontend pages/components, migrations, tests, and docs only when relevant.
3. Convert requirements into acceptance checks.
   - Make every requirement observable.
4. Add implementation cautions.
   - Preserve permissions, data visibility, audit logging, and architecture constraints.
5. End with the minimum validation plan.

## Required output shape

- **Objective**
- **In scope**
- **Out of scope**
- **Likely files**
- **Implementation notes**
- **Acceptance criteria**
- **Verification steps**
- **Risks / open questions**

## Quality bar

- Prefer file paths over vague subsystem names.
- State whether frontend, backend, or both are required.
- Mention migrations explicitly when models or database constraints may change.
- If the task relies on an earlier audit, carry forward only the proven facts.

## Read these references when relevant

- `references/handoff-template.md` for a reusable implementation-brief pattern.
