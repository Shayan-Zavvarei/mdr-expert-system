#!/usr/bin/env python3
"""List calibration case candidates from an MDL history export (Excel).

The export has one row per document and, after the summary columns, a sequence of
events: "1- Transmittal", "2- Comment", "3- Transmittal" ... each followed by Date,
POI, Rev. and Status columns. A transmittal carries a document revision from the
originator; a comment carries the reviewer's comments and status back.

Every comment event is one review round, so one candidate case:
  submission = the transmittal before it      (the document that was reviewed)
  comments   = the comment event itself       (the real comments + status)
  replies    = the transmittal after it, if any (the next revision, usually with the
               originator's replies to the comments)

Rounds with status COM / REJ teach the most. APP rounds are worth a few cases too:
they show whether the skills over-comment on a document that was simply approved.

Usage:
  python3 scripts/mdl_history.py private/mdl/<export>.xlsx [--status COM REJ APP] [--out FILE.md]

The output names real documents and transmittals: keep it in private/ (git-ignored).
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

PHASES = {"CD": "Conceptual Design", "BD": "Basic Design", "DD": "Detail Design"}


def load_rows(path: Path):
    try:
        import openpyxl  # type: ignore
    except ImportError:
        sys.exit("openpyxl is required: pip install openpyxl")
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    return [str(h or "").strip() for h in rows[0]], rows[1:]


def parse_events(header: list[str], row) -> list[dict]:
    events = []
    for i, h in enumerate(header):
        m = re.match(r"^(\d+)\s*-\s*(Transmittal|Comment)$", h, re.I)
        if not m:
            continue
        number, date, poi, rev, status = (row[i + k] if i + k < len(row) else None for k in range(5))
        if not any((number, date, poi, rev, status)):
            continue
        events.append({
            "seq": int(m.group(1)),
            "kind": m.group(2).lower(),
            "number": number or "(no number)",
            "date": date.date().isoformat() if hasattr(date, "date") else (str(date) if date else ""),
            "poi": poi or "",
            "rev": f"{int(rev):02d}" if isinstance(rev, (int, float)) else (str(rev) if rev is not None else ""),
            "status": status or "",
        })
    return events


def doc_fields(doc_no: str) -> dict:
    parts = (doc_no or "").split("-")
    if len(parts) >= 6:
        return {"phase": parts[2], "disc": parts[3], "type": parts[4]}
    return {"phase": "", "disc": "", "type": ""}


def candidates(header, rows, statuses):
    col = {h: i for i, h in enumerate(header)}
    out = []
    for row in rows:
        doc_no = row[col.get("DocumentNo", 0)]
        if not doc_no:
            continue
        title = row[col["Title"]] if "Title" in col else ""
        f = doc_fields(doc_no)
        events = parse_events(header, row)
        for i, ev in enumerate(events):
            if ev["kind"] != "comment" or (statuses and ev["status"] not in statuses):
                continue
            before = next((e for e in reversed(events[:i]) if e["kind"] == "transmittal"), None)
            after = next((e for e in events[i + 1:] if e["kind"] == "transmittal"), None)
            out.append({"doc": doc_no, "title": title or "", **f, "submission": before,
                        "comment": ev, "next": after})
    return out


def render(cands) -> str:
    lines = ["# Calibration case candidates", ""]
    by = Counter((c["disc"], c["comment"]["status"]) for c in cands)
    lines += ["## Count by discipline and status", "", "| Discipline | Status | Rounds |", "|---|---|---|"]
    lines += [f"| {d} | {s} | {n} |" for (d, s), n in sorted(by.items())]
    lines += ["", "## Rounds", "",
              "| # | Document | Phase | Type | Submission (Rev, POI) | Comment (status) | Next transmittal (replies) |",
              "|---|---|---|---|---|---|---|"]
    for n, c in enumerate(cands, 1):
        s, cm, nx = c["submission"], c["comment"], c["next"]
        sub = f"{s['number']} (Rev {s['rev']}, {s['poi']}, {s['date']})" if s else "(none)"
        com = f"{cm['number']} ({cm['status']}, {cm['date']})"
        nxt = f"{nx['number']} (Rev {nx['rev']}, {nx['poi']})" if nx else "(none yet)"
        lines.append(f"| {n} | {c['doc']} {c['title']} | {c['phase']} | {c['type']} | {sub} | {com} | {nxt} |")
    lines += ["",
              "Notes:",
              "- Rounds of the same document resemble each other; keep holdout cases on other documents.",
              "- A comment event with no transmittal number exists only in the MDL; ask where its file is."]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xlsx")
    ap.add_argument("--status", nargs="*", default=["COM", "REJ", "APP"])
    ap.add_argument("--out")
    args = ap.parse_args()
    header, rows = load_rows(Path(args.xlsx))
    text = render(candidates(header, rows, set(args.status)))
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        print(f"written {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
