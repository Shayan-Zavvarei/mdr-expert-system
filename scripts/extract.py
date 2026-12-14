#!/usr/bin/env python3
"""Pull text and reviewer markup out of Word and PDF files.

Real comments are rarely in the body text: in Word they are comments and tracked
changes, in PDF they are annotations. This script gets all three.

Usage:
  python3 scripts/extract.py text     FILE.docx            # body text, tables kept in order
  python3 scripts/extract.py comments FILE.docx|FILE.pdf   # comments, tracked changes, annotations
  add --json for machine-readable output

PDF support needs pypdf (pip install pypdf). Scanned PDFs have no text layer and
hand-drawn markups have no text: read those pages as images instead.
"""

from __future__ import annotations

import argparse
import json
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


# ---------------------------------------------------------------- Word helpers

def _docx_xml(path: Path, part: str):
    with zipfile.ZipFile(path) as z:
        if part not in z.namelist():
            return None
        return ET.fromstring(z.read(part))


def _para_text(p) -> str:
    out = []
    for el in p.iter():
        if el.tag == W + "t":  # deleted text (w:delText) is left out on purpose
            out.append(el.text or "")
        elif el.tag == W + "tab":
            out.append("\t")
        elif el.tag in (W + "br", W + "cr"):
            out.append("\n")
    return "".join(out)


def docx_text(path: Path) -> str:
    root = _docx_xml(path, "word/document.xml")
    if root is None:
        sys.exit("Not a Word .docx file (word/document.xml missing). Convert .doc to .docx first.")
    body = root.find(W + "body")
    lines: list[str] = []
    for block in body:
        if block.tag == W + "p":
            lines.append(_para_text(block))
        elif block.tag == W + "tbl":
            for row in block.iter(W + "tr"):
                cells = [" ".join(_para_text(p) for p in tc.iter(W + "p")).strip() for tc in row.iter(W + "tc")]
                lines.append("| " + " | ".join(cells) + " |")
            lines.append("")
    return "\n".join(lines)


def docx_markup(path: Path) -> list[dict]:
    items: list[dict] = []
    comments = _docx_xml(path, "word/comments.xml")
    doc = _docx_xml(path, "word/document.xml")

    # Text each comment is anchored to, collected by walking the body in order.
    anchors: dict[str, list[str]] = {}
    if doc is not None:
        open_ids: set[str] = set()
        for el in doc.iter():
            if el.tag == W + "commentRangeStart":
                open_ids.add(el.get(W + "id"))
                anchors.setdefault(el.get(W + "id"), [])
            elif el.tag == W + "commentRangeEnd":
                open_ids.discard(el.get(W + "id"))
            elif el.tag == W + "t" and open_ids:
                for cid in open_ids:
                    anchors[cid].append(el.text or "")

    if comments is not None:
        for c in comments.iter(W + "comment"):
            cid = c.get(W + "id")
            items.append({
                "kind": "comment",
                "id": cid,
                "author": c.get(W + "author", ""),
                "date": c.get(W + "date", ""),
                "anchor": "".join(anchors.get(cid, [])).strip(),
                "text": "\n".join(_para_text(p) for p in c.iter(W + "p")).strip(),
            })

    if doc is not None:
        for tag, kind, text_tag in ((W + "ins", "insertion", W + "t"), (W + "del", "deletion", W + "delText")):
            for el in doc.iter(tag):
                text = "".join(t.text or "" for t in el.iter(text_tag)).strip()
                if text:
                    items.append({
                        "kind": kind,
                        "author": el.get(W + "author", ""),
                        "date": el.get(W + "date", ""),
                        "text": text,
                    })
    return items


# ----------------------------------------------------------------- PDF helpers

SKIP_SUBTYPES = {"/Popup", "/Link", "/Widget"}


def pdf_markup(path: Path) -> list[dict]:
    try:
        from pypdf import PdfReader  # type: ignore
    except ImportError:
        sys.exit("pypdf is required for PDF files: pip install pypdf")
    reader = PdfReader(str(path))
    items: list[dict] = []
    for page_no, page in enumerate(reader.pages, start=1):
        annots = page.get("/Annots")
        if not annots:
            continue
        for ref in annots:
            a = ref.get_object()
            subtype = str(a.get("/Subtype", ""))
            if subtype in SKIP_SUBTYPES:
                continue
            text = str(a.get("/Contents", "") or "").strip()
            rich = a.get("/RC")
            items.append({
                "kind": subtype.lstrip("/").lower() or "annotation",
                "page": page_no,
                "author": str(a.get("/T", "") or ""),
                "subject": str(a.get("/Subj", "") or ""),
                "date": str(a.get("/M", "") or ""),
                "text": text,
                "has_rich_text": rich is not None,
                "rect": [round(float(x), 1) for x in a.get("/Rect", [])],
            })
    return items


# ------------------------------------------------------------------------ main

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["text", "comments"])
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    path = Path(args.file)
    ext = path.suffix.lower()

    if args.what == "text":
        if ext != ".docx":
            sys.exit("text works on .docx only. Read PDFs directly (as pages/images).")
        print(docx_text(path))
        return

    if ext == ".docx":
        items = docx_markup(path)
    elif ext == ".pdf":
        items = pdf_markup(path)
    else:
        sys.exit("comments works on .docx and .pdf files.")

    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
        return
    if not items:
        print("No comments, tracked changes or annotations found. "
              "The comments may be in a table (use `text`) or drawn by hand (read the pages as images).")
        return
    for i, it in enumerate(items, start=1):
        where = f"p.{it['page']}" if "page" in it else (f"on: \"{it['anchor'][:80]}\"" if it.get("anchor") else "")
        who = it.get("author") or "?"
        print(f"{i}. [{it['kind']}] {where} ({who})")
        if it.get("subject"):
            print(f"   subject: {it['subject']}")
        print(f"   {it['text'] or '(no text: graphic markup, look at the page)'}")


if __name__ == "__main__":
    main()
