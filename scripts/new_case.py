#!/usr/bin/env python3
"""Create a calibration case folder under cases/ and copy the files into it.

Usage:
  python3 scripts/new_case.py --phase <id> --discipline STR \
      [--doc-type DWG] [--language fa|en|mixed] [--holdout auto|yes|no] \
      [--submission FILE ...] [--comments FILE ...] [--replies FILE ...]

Case ids look like <phase>-<discipline>-<nnn>, e.g. detail-str-004.
With --holdout auto (the default) every fifth case of a phase is a holdout case.
The folder is created in ./cases of the current directory unless --cases-dir is given.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import dump_yaml, load_phases  # noqa: E402


def next_number(cases_dir: Path, prefix: str) -> int:
    pattern = re.compile(rf"^{re.escape(prefix)}-(\d{{3}})$")
    nums = [int(m.group(1)) for d in cases_dir.glob(f"{prefix}-*") if (m := pattern.match(d.name))]
    return max(nums, default=0) + 1


def count_phase_cases(cases_dir: Path, phase: str) -> int:
    return sum(1 for d in cases_dir.glob(f"{phase}-*") if (d / "case.yaml").exists())


def copy_in(files: list[str], dest: Path) -> list[str]:
    dest.mkdir(parents=True, exist_ok=True)
    names = []
    for f in files or []:
        src = Path(f).expanduser()
        if not src.is_file():
            sys.exit(f"Not a file: {src}")
        shutil.copy2(src, dest / src.name)
        names.append(src.name)
    return names


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--phase", required=True)
    ap.add_argument("--discipline", required=True, help="discipline code, e.g. STR, ARC, MEC")
    ap.add_argument("--doc-type", default="", help="DWG, CAL, SPC, RPT, DS, ...")
    ap.add_argument("--language", default="", choices=["", "fa", "en", "mixed"])
    ap.add_argument("--holdout", default="auto", choices=["auto", "yes", "no"])
    ap.add_argument("--submission", nargs="*", default=[])
    ap.add_argument("--comments", nargs="*", default=[], help="real comment sheet(s) / marked-up PDF")
    ap.add_argument("--replies", nargs="*", default=[], help="real reply sheet(s)")
    ap.add_argument("--cases-dir", default="cases")
    args = ap.parse_args()

    phase_ids = {p.get("id") for p in load_phases()}
    if phase_ids and args.phase not in phase_ids:
        sys.exit(f"Unknown phase {args.phase!r}. Known: {', '.join(sorted(phase_ids))}")
    if not phase_ids:
        print("warning: phases.yaml is empty; the phase id is not checked.", file=sys.stderr)

    cases_dir = Path(args.cases_dir)
    cases_dir.mkdir(exist_ok=True)
    disc = args.discipline.upper()
    prefix = f"{args.phase}-{disc.lower()}"
    case_id = f"{prefix}-{next_number(cases_dir, prefix):03d}"
    root = cases_dir / case_id

    if args.holdout == "auto":
        holdout = (count_phase_cases(cases_dir, args.phase) + 1) % 5 == 0
    else:
        holdout = args.holdout == "yes"

    root.mkdir()
    (root / "claude").mkdir()
    submission = copy_in(args.submission, root / "submission")
    comments = copy_in(args.comments, root / "actual" / "comments")
    replies = copy_in(args.replies, root / "actual" / "replies")

    dump_yaml(
        {
            "id": case_id,
            "phase": args.phase,
            "discipline": disc,
            "doc_type": args.doc_type.upper(),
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
