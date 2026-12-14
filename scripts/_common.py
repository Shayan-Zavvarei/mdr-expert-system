"""Shared helpers for the mdr-review scripts (standard library + PyYAML only)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent


def load_yaml(path: Path):
    try:
        import yaml  # type: ignore
    except ImportError:
        sys.exit("PyYAML is required: pip install pyyaml")
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def dump_yaml(data, path: Path) -> None:
    import yaml  # type: ignore

    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)


def load_disciplines() -> list[dict]:
    data = load_yaml(PLUGIN_ROOT / "disciplines.yaml")
    return data.get("disciplines") or []


def find_discipline(key: str) -> dict | None:
    """Look a discipline up by id, code, name or alias (case-insensitive)."""
    k = key.strip().lower()
    for d in load_disciplines():
        names = [d.get("id", ""), str(d.get("code", "")), d.get("name_en", ""), d.get("name_fa", "")]
        names += [str(a) for a in d.get("aliases") or []]
        if k in (n.lower() for n in names):
            return d
    return None


def skill_version() -> str:
    """Short git commit of the plugin, with '+dirty' when there are uncommitted changes."""
    try:
        sha = subprocess.run(
            ["git", "-C", str(PLUGIN_ROOT), "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "unversioned"
    dirty = subprocess.run(
        ["git", "-C", str(PLUGIN_ROOT), "status", "--porcelain", "--", "skills", "shared"],
        capture_output=True, text=True,
    ).stdout.strip()
    return f"{sha}+dirty" if dirty else sha
