#!/usr/bin/env python3
"""Generate a discipline skill (skills/<id>/) from templates/discipline-skill/ and disciplines.yaml.

Usage:
  python3 scripts/new_discipline.py <id>
  python3 scripts/new_discipline.py --all     # every discipline without a skill yet
  python3 scripts/new_discipline.py --list
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import PLUGIN_ROOT, find_discipline, load_disciplines  # noqa: E402

TEMPLATE = PLUGIN_ROOT / "templates" / "discipline-skill"
SKILLS = PLUGIN_ROOT / "skills"
RESERVED = {"review", "reply", "calibrate", "new-case", "new-discipline", "score"}


def _join(value) -> str:
    if value is None:
        return "(not specified)"
    if isinstance(value, list):
        return ", ".join(str(v) for v in value) or "(not specified)"
    return " ".join(str(value).split()) or "(not specified)"


def placeholders(d: dict) -> dict[str, str]:
    aliases = d.get("aliases") or []
    refs = d.get("references") or []
    return {
        "{{id}}": d["id"],
        "{{code}}": d.get("code", ""),
        "{{code_lower}}": d.get("code", d["id"]).lower(),
        "{{name_en}}": d.get("name_en", d["id"]),
        "{{name_fa}}": d.get("name_fa", d.get("name_en", d["id"])),
        "{{scope}}": _join(d.get("scope")),
        "{{references}}": "\n".join(f"- {r}" for r in refs) or "- (not specified)",
        "{{typical_documents}}": _join(d.get("typical_documents")),
        "{{aliases_clause}}": f"; also called {', '.join(map(str, aliases))}" if aliases else "",
    }


def generate(d: dict) -> Path:
    did = d.get("id", "")
    if not did or not all(c.islower() or c.isdigit() or c == "-" for c in did):
        sys.exit(f"Invalid id {did!r}: use lowercase letters, digits and hyphens.")
    if did in RESERVED:
        sys.exit(f"{did!r} is the name of a core skill; choose another id.")
    target = SKILLS / did
    if target.exists():
        sys.exit(f"{target} already exists; edit it directly rather than regenerating.")
    shutil.copytree(TEMPLATE, target)
    subs = placeholders(d)
    for path in target.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for key, value in subs.items():
            text = text.replace(key, value)
        path.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("discipline_id", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    items = load_disciplines()
    if args.list or not (args.discipline_id or args.all):
        if not items:
            print("disciplines.yaml has no disciplines yet.")
        for d in items:
            exists = (SKILLS / d["id"]).exists()
            print(f"{d.get('code', '?'):<5} {d['id']:<16} {'skill ok' if exists else 'NO SKILL'}  {d.get('name_en', '')} / {d.get('name_fa', '')}")
        return

    if args.all:
        todo = [d for d in items if not (SKILLS / d["id"]).exists()]
        if not todo:
            print("Every discipline already has a skill.")
        for d in todo:
            print(f"created {generate(d).relative_to(PLUGIN_ROOT)}")
        return

    match = find_discipline(args.discipline_id)
    if match is None:
        sys.exit(f"{args.discipline_id!r} is not in disciplines.yaml. Add it there first.")
    print(f"created {generate(match).relative_to(PLUGIN_ROOT)}")


if __name__ == "__main__":
    main()
