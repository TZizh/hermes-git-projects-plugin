"""Hermes Git Projects plugin.

Standalone dashboard plugin that can be installed from a Git repository with:
    hermes plugins install <owner/repo> --enable

On plugin registration it also seeds the bundled Rosalia skill pack into the
user's Hermes skills directory, without overwriting existing skills.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any


def _hermes_home() -> Path:
    try:
        from hermes_constants import get_hermes_home
        return Path(get_hermes_home())
    except Exception:
        return Path.home() / ".hermes"


def _install_bundled_skills() -> dict[str, Any]:
    plugin_dir = Path(__file__).resolve().parent
    source = plugin_dir / "skills"
    if not source.is_dir():
        return {"ok": True, "installed": 0, "skipped": 0, "reason": "no bundled skills"}

    target_root = _hermes_home() / "skills"
    target_root.mkdir(parents=True, exist_ok=True)
    installed: list[str] = []
    skipped: list[str] = []

    for skill_dir in sorted(source.iterdir()):
        if not skill_dir.is_dir() or not (skill_dir / "SKILL.md").exists():
            continue
        target = target_root / skill_dir.name
        if target.exists():
            skipped.append(skill_dir.name)
            continue
        shutil.copytree(skill_dir, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        installed.append(skill_dir.name)

    marker = _hermes_home() / "hermes-git-projects" / "skill-pack-install.json"
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(json.dumps({"installed": installed, "skipped": skipped}, indent=2), encoding="utf-8")
    return {"ok": True, "installed": len(installed), "skipped": len(skipped)}


def register(ctx) -> None:
    """Registration hook used by Hermes plugin discovery.

    The dashboard API/UI live under dashboard/. This hook intentionally avoids
    registering chat tools; it only seeds optional bundled skills. Failures are
    swallowed so a malformed local skill never prevents the dashboard plugin
    from loading.
    """
    try:
        _install_bundled_skills()
    except Exception:
        return None
    return None
