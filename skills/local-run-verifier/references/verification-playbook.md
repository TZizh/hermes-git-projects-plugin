# Verification Playbook

## Split frontend/backend apps

### Backend first when
- The task changed models, serializers, views, URLs, permissions, or settings.

Recommended lightweight sequence:
1. `python3 -m py_compile` on touched Python files or modules when practical.
2. `python3 manage.py check`
3. Framework-specific tests only if already present and scoped.

### Frontend first when
- The task changed routes, pages, components, CSS modules, or API wiring.

Recommended lightweight sequence:
1. `npm run build`
2. `npm run lint` if lint is configured and the codebase appears lint-clean enough to make the result meaningful.

### Full-stack changes
- Run backend and frontend checks separately.
- Treat an unchanged side as lower priority, not zero priority, when integrations changed.

## Evidence rules
- Report commands exactly.
- Distinguish environment/setup failures from code failures.
- If a prior report already mentions known failures, say whether you reproduced them.
