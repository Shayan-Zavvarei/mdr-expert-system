#!/usr/bin/env python3
"""Record calibration scores and report progress.

Usage:
  python3 scripts/score.py add cases/<id>/calibration.json   # append one row to eval/scores.csv
  python3 scripts/score.py report [--by discipline|design_phase|doc_type|poi]

calibration.json is written by the calibrate skill. Reviewer mode:
  {"case": "...", "mode": "reviewer", "counts": {"real": 0, "claude": 0, "matched": 0,
   "partial": 0, "missed": 0, "not_inferable": 0, "valid_extra": 0, "invalid": 0,
   "trivial": 0}, "code_match": 1, "major_recall": null}
Responder mode:
  {"case": "...", "mode": "responder", "counts": {"comments": 0, "decision_match": 0,
   "same": 0, "better": 0, "worse": 0, "different": 0, "specificity_sum": 0}}

scores.csv holds only ids and numbers, never document content, so it is safe to commit.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import PLUGIN_ROOT, load_yaml, skill_version  # noqa: E402

SCORES = PLUGIN_ROOT / "eval" / "scores.csv"
FIELDS = [
    "date", "case", "discipline", "design_phase", "doc_type", "poi", "mode", "holdout", "skill_version",
    "n_real", "n_claude", "matched", "partial", "missed", "not_inferable",
    "valid_extra", "invalid", "trivial",
    "recall", "recall_inferable", "precision", "major_recall", "code_match",
    "decision_agreement", "substance_ok", "mean_specificity",
]
METRICS = ["recall", "recall_inferable", "precision", "major_recall", "code_match",
           "decision_agreement", "substance_ok", "mean_specificity"]


def _ratio(num: float, den: float):
    return round(num / den, 3) if den else ""


def add(cal_path: Path) -> None:
    cal = json.loads(cal_path.read_text(encoding="utf-8"))
    case_yaml = cal_path.parent / "case.yaml"
    meta = load_yaml(case_yaml) if case_yaml.exists() else {}
    c = cal["counts"]
    row = {k: "" for k in FIELDS}
    row.update({
        "date": dt.date.today().isoformat(),
        "case": cal["case"],
        "discipline": meta.get("discipline", ""),
        "design_phase": meta.get("design_phase", ""),
        "doc_type": meta.get("doc_type", ""),
        "poi": meta.get("poi", ""),
        "mode": cal["mode"],
        "holdout": int(bool(meta.get("holdout"))),
        "skill_version": cal.get("skill_version") or skill_version(),
    })
    if cal["mode"] == "reviewer":
        real, claude = c["real"], c["claude"]
        hit = c["matched"] + 0.5 * c["partial"]
        row.update({
            "n_real": real, "n_claude": claude,
            **{k: c.get(k, 0) for k in ("matched", "partial", "missed", "not_inferable",
                                         "valid_extra", "invalid", "trivial")},
            "recall": _ratio(hit, real),
            "recall_inferable": _ratio(hit, real - c.get("not_inferable", 0)),
            "precision": _ratio(c["matched"] + c["partial"] + c.get("valid_extra", 0), claude),
            "major_recall": "" if cal.get("major_recall") is None else cal["major_recall"],
            "code_match": "" if cal.get("code_match") is None else int(cal["code_match"]),
        })
    elif cal["mode"] == "responder":
        n = c["comments"]
        row.update({
            "n_real": n,
            "decision_agreement": _ratio(c["decision_match"], n),
            "substance_ok": _ratio(c["same"] + c["better"], n),
            "mean_specificity": _ratio(c["specificity_sum"], n),
        })
    else:
        sys.exit(f"unknown mode {cal['mode']!r}")

    SCORES.parent.mkdir(exist_ok=True)
    new = not SCORES.exists() or SCORES.stat().st_size == 0
    with open(SCORES, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)
    print(f"added {row['case']} ({row['mode']}, holdout={row['holdout']}, version {row['skill_version']})")


def _mean(values):
    nums = [float(v) for v in values if v not in ("", None)]
    return f"{sum(nums) / len(nums):.2f}" if nums else "-"


def report(by: str) -> None:
    if not SCORES.exists():
        print("No scores yet. Run a calibration first.")
        return
    rows = list(csv.DictReader(open(SCORES, encoding="utf-8")))
    for mode, metrics in (("reviewer", METRICS[:5]), ("responder", METRICS[5:])):
        mrows = [r for r in rows if r["mode"] == mode]
        if not mrows:
            continue
        print(f"\n## {mode} mode\n")
        for title, subset in (("Holdout cases (the honest number)", [r for r in mrows if r["holdout"] == "1"]),
                              ("Training cases", [r for r in mrows if r["holdout"] != "1"])):
            if not subset:
                continue
            print(f"### {title}\n")
            groups = defaultdict(list)
            for r in subset:
                groups[r.get(by) or "-"].append(r)
            print(f"| {by} | cases | " + " | ".join(metrics) + " |")
            print("|---|---|" + "---|" * len(metrics))
            for key in sorted(groups):
                g = groups[key]
                print(f"| {key} | {len(g)} | " + " | ".join(_mean(r[m] for r in g) for m in metrics) + " |")
            print()
        print("### Trend by skill version (all cases, in order of first use)\n")
        order: list[str] = []
        for r in mrows:
            if r["skill_version"] not in order:
                order.append(r["skill_version"])
        print("| version | cases | " + " | ".join(metrics) + " |")
        print("|---|---|" + "---|" * len(metrics))
        for v in order:
            g = [r for r in mrows if r["skill_version"] == v]
            print(f"| {v} | {len(g)} | " + " | ".join(_mean(r[m] for r in g) for m in metrics) + " |")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("calibration_json")
    r = sub.add_parser("report")
    r.add_argument("--by", default="discipline", choices=["discipline", "design_phase", "doc_type", "poi"])
    args = ap.parse_args()
    if args.cmd == "add":
        add(Path(args.calibration_json))
    else:
        report(args.by)


if __name__ == "__main__":
    main()
