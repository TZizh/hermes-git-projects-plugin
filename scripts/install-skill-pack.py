#!/usr/bin/env python3
"""Install bundled skill pack from this plugin repo into ~/.hermes/skills.
Does not overwrite existing skills unless --force is passed.
"""
from __future__ import annotations
import argparse, shutil
from pathlib import Path

try:
    from hermes_constants import get_hermes_home
    HERMES_HOME = Path(get_hermes_home())
except Exception:
    HERMES_HOME = Path.home() / ".hermes"

parser = argparse.ArgumentParser()
parser.add_argument("--force", action="store_true", help="overwrite existing skills with bundled copies")
args = parser.parse_args()
source = Path(__file__).resolve().parents[1] / "skills"
target_root = HERMES_HOME / "skills"
target_root.mkdir(parents=True, exist_ok=True)
installed = skipped = overwritten = 0
for skill in sorted(source.iterdir()):
    if not skill.is_dir() or not (skill / "SKILL.md").exists():
        continue
    target = target_root / skill.name
    if target.exists():
        if not args.force:
            skipped += 1
            continue
        shutil.rmtree(target)
        overwritten += 1
    shutil.copytree(skill, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    installed += 1
print(f"Installed {installed} skills into {target_root} ({skipped} skipped, {overwritten} overwritten).")
print("Start a new Hermes session or run /reload-skills to make them available.")
