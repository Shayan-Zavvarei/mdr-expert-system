#!/usr/bin/env python3
"""Generate a phase skill (skills/phase-<id>/) from templates/phase-skill/ and phases.yaml.

Usage:
  python3 scripts/new_phase.py <phase-id>
  python3 scripts/new_phase.py --all      # every phase in phases.yaml without a skill yet
  python3 scripts/new_phase.py --list
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import PLUGIN_ROOT, load_phases  # noqa: E402

TEMPLATE = PLUGIN_ROOT / "templates" / "phase-skill"
SKILLS = PLUGIN_ROOT / "skills"


def _join(value) -> str:
    if value is None:
        return "(not specified)"
    if isinstance(value, list):
        return ", ".join(str(v) for v in value) or "(not specified)"
    return " ".join(str(value).split()) or "(not specified)"


def placeholders(phase: dict) -> dict[str, str]:
    aliases = phase.get("aliases") or []
    return {
        "{{id}}": phase["id"],
        "{{name_en}}": phase.get("name_en", phase["id"]),
        "{{name_fa}}": phase.get("name_fa", phase.get("name_en", phase["id"])),
        "{{PHASE_NAME}}": phase.get("name_en", phase["id"]),
        "{{purpose}}": _join(phase.get("purpose")),
        "{{issue_purposes}}": _join(phase.get("issue_purposes")),
        "{{typical_documents}}": _join(phase.get("typical_documents")),
        "{{out_of_scope}}": _join(phase.get("out_of_scope")),
        "{{aliases_clause}}": f", also called {', '.join(map(str, aliases))}" if aliases else "",
    }


def generate(phase: dict) -> Path:
    pid = phase.get("id", "")
    if not pid or not all(c.islower() or c.isdigit() or c == "-" for c in pid):
        sys.exit(f"Invalid phase id {pid!r}: use lowercase letters, digits and hyphens.")
    target = SKILLS / f"phase-{pid}"
    if target.exists():
        sys.exit(f"{target} already exists; edit it directly rather than regenerating.")
    shutil.copytree(TEMPLATE, target)
    subs = placeholders(phase)
    for path in target.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for key, value in subs.items():
            text = text.replace(key, value)
        path.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phase_id", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    phases = load_phases()
    if args.list or not (args.phase_id or args.all):
        if not phases:
            print("phases.yaml has no phases yet.")
        for p in sorted(phases, key=lambda p: p.get("order", 0)):
            exists = (SKILLS / f"phase-{p['id']}").exists()
            print(f"{p.get('order', '?'):>3}  {p['id']:<24} {'skill ok' if exists else 'NO SKILL'}  {p.get('name_en', '')} / {p.get('name_fa', '')}")
        return

    if args.all:
        todo = [p for p in phases if not (SKILLS / f"phase-{p['id']}").exists()]
        if not todo:
            print("Every phase already has a skill.")
        for p in todo:
            print(f"created {generate(p).relative_to(PLUGIN_ROOT)}")
        return

    match = [p for p in phases if p.get("id") == args.phase_id]
    if not match:
        sys.exit(f"Phase {args.phase_id!r} is not in phases.yaml. Add it there first.")
    print(f"created {generate(match[0]).relative_to(PLUGIN_ROOT)}")


if __name__ == "__main__":
    main()
