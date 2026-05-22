# Handoff Template

## Objective
One paragraph. Describe the desired end state, not just the ticket title.

## In scope
- Concrete changes expected.
- User-visible behaviors that must work.
- Role/permission changes, if any.

## Out of scope
- Explicitly exclude redesigns, refactors, dependency swaps, or unrelated cleanup.

## Likely files
- `path/to/file.ext` — why it matters
- `path/to/other.ext` — why it matters

## Implementation notes
- Preserve existing architecture unless there is explicit approval to redesign.
- Keep business rules and customer-visible constraints intact.
- Prefer minimal diffs that satisfy the requirement.

## Acceptance criteria
- Write each criterion so it can be tested or observed.
- Include role-based expectations where relevant.
- Include audit/logging expectations when status or assignment changes are involved.

## Verification steps
- Smallest command set that gives useful confidence.
- Separate frontend and backend checks when the repo is split.

## Risks / open questions
- Unknown API contracts
- Missing pages or endpoints
- Seed/data assumptions
- Env or dependency gaps
