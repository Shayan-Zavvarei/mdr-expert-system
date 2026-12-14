#!/usr/bin/env python3
"""Create a calibration case folder under cases/ and copy the files into it.

Usage:
  python3 scripts/new_case.py --discipline STR \
      [--design-phase CD|BD|DD] [--doc-type DWG] [--poi IFA] [--project NAME] \
      [--language fa|en|mixed] [--holdout auto|yes|no] \
      [--submission FILE ...] [--comments FILE ...] [--replies FILE ...]

--discipline accepts the id, code or any alias from disciplines.yaml.
Case ids look like <code>-<nnn>, e.g. str-004.
With --holdout auto (the default) every fifth case of a discipline is a holdout case.
The folder is created in ./cases of the current directory unless --cases-dir is given.
case.yaml stays local (cases/ is git-ignored), so the project name may go in it.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import dump_yaml, find_discipline, load_disciplines  # noqa: E402


def existing_numbers(cases_dir: Path, prefix: str) -> list[int]:
    pattern = re.compile(rf"^{re.escape(prefix)}-(\d{{3}})$")
    return [int(m.group(1)) for d in cases_dir.glob(f"{prefix}-*") if (m := pattern.match(d.name))]


def copy_in(files: list[str], dest: Path, move: bool = False) -> list[str]:
    dest.mkdir(parents=True, exist_ok=True)
    names = []
    for f in files or []:
        src = Path(f).expanduser()
        if not src.is_file():
            sys.exit(f"Not a file: {src}")
        (shutil.move if move else shutil.copy2)(str(src), str(dest / src.name))
        names.append(src.name)
    return names


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--discipline", required=True, help="id, code or alias, e.g. STR, structural, Structure")
    ap.add_argument("--design-phase", default="", choices=["", "CD", "BD", "DD"], help="Conceptual / Basic / Detail design")
    ap.add_argument("--doc-type", default="", help="DWG, DIA, RP, CAL, MTO ...")
    ap.add_argument("--poi", default="", help="purpose of issue: IFA, IFC, AFC")
    ap.add_argument("--rev", default="", help="revision that was reviewed, e.g. 01")
    ap.add_argument("--project", default="", help="local label only; never leaves this machine")
    ap.add_argument("--language", default="", choices=["", "fa", "en", "mixed"])
    ap.add_argument("--holdout", default="auto", choices=["auto", "yes", "no"])
    ap.add_argument("--submission", nargs="*", default=[])
    ap.add_argument("--comments", nargs="*", default=[], help="real comment sheet(s) / letter / marked-up PDF")
    ap.add_argument("--replies", nargs="*", default=[], help="real reply sheet(s) / letter")
    ap.add_argument("--cases-dir", default="cases")
    ap.add_argument("--move", action="store_true", help="move the files instead of copying (saves disk space)")
    args = ap.parse_args()

    disc = find_discipline(args.discipline)
    if disc is None:
        known = ", ".join(f"{d.get('code')} ({d.get('id')})" for d in load_disciplines())
        sys.exit(f"Unknown discipline {args.discipline!r}. Known: {known}")
    code = str(disc.get("code") or disc["id"]).upper()

    cases_dir = Path(args.cases_dir)
    cases_dir.mkdir(exist_ok=True)
    prefix = code.lower()
    nums = existing_numbers(cases_dir, prefix)
    number = max(nums, default=0) + 1
    case_id = f"{prefix}-{number:03d}"
    root = cases_dir / case_id

    if args.holdout == "auto":
        holdout = (len(nums) + 1) % 5 == 0
    else:
        holdout = args.holdout == "yes"

    root.mkdir()
    (root / "claude").mkdir()
    submission = copy_in(args.submission, root / "submission", args.move)
    comments = copy_in(args.comments, root / "actual" / "comments", args.move)
    replies = copy_in(args.replies, root / "actual" / "replies", args.move)

    dump_yaml(
        {
            "id": case_id,
            "discipline": code,
            "skill": disc["id"],
            "design_phase": args.design_phase,
            "doc_type": args.doc_type.upper(),
            "poi": args.poi.upper(),
            "rev": args.rev,
            "project": args.project,
            "language": args.language,
            "holdout": holdout,
            "created": dt.date.today().isoformat(),
            "files": {"submission": submission, "comments": comments, "replies": replies},
            "runs": [],
        },
        root / "case.yaml",
    )
    print(f"created {root}")
    print(f"holdout: {'yes (score only, never write lessons from it)' if holdout else 'no'}")
    if not submission:
        print(f"next: put the submitted document in {root / 'submission'}/")


if __name__ == "__main__":
    main()
