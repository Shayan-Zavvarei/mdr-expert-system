#!/usr/bin/env python3
"""Read an ASCII DXF (for example made from a DWG with LibreDWG's dwg2dxf) without
any third-party package.

Usage:
  python3 scripts/dxf_tool.py summary FILE.dxf                 # layers, blocks, entity counts, extents
  python3 scripts/dxf_tool.py text    FILE.dxf [--window x0 y0 x1 y1]   # every text, sorted by position
  python3 scripts/dxf_tool.py render  FILE.dxf OUT.png [--window x0 y0 x1 y1] [--size 2400]
  python3 scripts/dxf_tool.py frames  FILE.dxf                 # likely sheet frames (title blocks)

Model space only; block references (INSERT) are expanded with their scale, rotation
and position. Text is not drawn in renders: use `text` for it, with --window to
read one sheet at a time.
"""

from __future__ import annotations

import argparse
import math
import re
import struct
import sys
import zlib
from collections import Counter, defaultdict
from pathlib import Path

# ----------------------------------------------------------------------------- parse


def _decode(raw: bytes) -> str:
    m = re.search(rb"\$DWGCODEPAGE\s*\r?\n\s*3\s*\r?\n\s*(\S+)", raw[:200000])
    codepage = m.group(1).decode("ascii", "ignore").upper() if m else ""
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        enc = {"ANSI_1256": "cp1256", "ANSI_1252": "cp1252"}.get(codepage, "cp1256")
        return raw.decode(enc, errors="replace")


def read_pairs(path: Path):
    lines = _decode(path.read_bytes()).splitlines()
    for i in range(0, len(lines) - 1, 2):
        try:
            yield int(lines[i].strip()), lines[i + 1]
        except ValueError:
            continue


class Entity:
    __slots__ = ("type", "codes")

    def __init__(self, etype: str):
        self.type = etype
        self.codes: list[tuple[int, str]] = []

    def get(self, code: int, default=None):
        for c, v in self.codes:
            if c == code:
                return v
        return default

    def getf(self, code: int, default=0.0) -> float:
        v = self.get(code)
        try:
            return float(v) if v is not None else default
        except ValueError:
            return default

    def all(self, code: int) -> list[str]:
        return [v for c, v in self.codes if c == code]


def parse(path: Path):
    """Return (layers, blocks{name: [entities]}, modelspace [entities])."""
    section = None
    layers: list[str] = []
    blocks: dict[str, list[Entity]] = {}
    model: list[Entity] = []
    current: Entity | None = None
    block_name: str | None = None
    block_is_paper = False
    in_layer_table = False
    sink: list[Entity] | None = None
    pending_name = False

    for code, value in read_pairs(path):
        v = value.strip()
        if code == 0:
            if current is not None and sink is not None:
                sink.append(current)
            current = None
            if v == "SECTION":
                pending_name = True
                continue
            if v == "ENDSEC":
                section = None
                continue
            if section == "TABLES":
                if v == "TABLE":
                    in_layer_table = False
                elif v == "LAYER":
                    in_layer_table = True
                    current = Entity("LAYER")
                    sink = None
                continue
            if section == "BLOCKS":
                if v == "BLOCK":
                    current = Entity("BLOCK")
                    block_name = None
                    sink = None
                    continue
                if v == "ENDBLK":
                    block_name = None
                    sink = None
                    continue
                current = Entity(v)
                sink = blocks.setdefault(block_name, []) if block_name and not block_is_paper else None
                continue
            if section == "ENTITIES":
                current = Entity(v)
                sink = model
                continue
            continue
        if pending_name and code == 2:
            section = v
            pending_name = False
            continue
        if current is None:
            continue
        if current.type == "LAYER" and in_layer_table and code == 2:
            layers.append(v)
            continue
        if current.type == "BLOCK" and code == 2:
            block_name = v
            block_is_paper = v.upper().startswith("*PAPER_SPACE")
            continue
        if current.type == "BLOCK":
            continue
        if current.type in ("TEXT", "MTEXT", "ATTRIB", "ATTDEF", "DIMENSION"):
            current.codes.append((code, value))  # keep spaces in text
        else:
            current.codes.append((code, v))
        if section == "ENTITIES" and code == 67 and v == "1":
            current.type = "_PAPER_" + current.type  # paper-space entity in ENTITIES
    if current is not None and sink is not None:
        sink.append(current)
    return layers, blocks, model


# ------------------------------------------------------------------- geometry


def _tf(scale_x, scale_y, rot, dx, dy):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return (scale_x * c, -scale_y * s, scale_x * s, scale_y * c, dx, dy)


def _compose(a, b):
    """a after b."""
    a0, a1, a2, a3, a4, a5 = a
    b0, b1, b2, b3, b4, b5 = b
    return (a0 * b0 + a1 * b2, a0 * b1 + a1 * b3, a2 * b0 + a3 * b2, a2 * b1 + a3 * b3,
            a0 * b4 + a1 * b5 + a4, a2 * b4 + a3 * b5 + a5)


def _apply(t, x, y):
    return t[0] * x + t[1] * y + t[4], t[2] * x + t[3] * y + t[5]


def _arc_points(cx, cy, r, a0, a1, n=24):
    if a1 < a0:
        a1 += 360
    steps = max(4, int(n * (a1 - a0) / 360) + 1)
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / steps)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / steps))) for i in range(steps + 1)]


def polylines(entities, blocks, t=(1, 0, 0, 1, 0, 0), depth=0, out=None, texts=None):
    """Flatten entities into world-space polylines (and texts with world positions)."""
    out = [] if out is None else out
    pending_poly: list | None = None
    for e in entities:
        et = e.type
        if et.startswith("_PAPER_"):
            continue
        if et == "LINE":
            out.append([_apply(t, e.getf(10), e.getf(20)), _apply(t, e.getf(11), e.getf(21))])
        elif et == "LWPOLYLINE":
            xs, ys = [float(x) for x in e.all(10)], [float(y) for y in e.all(20)]
            pts = [_apply(t, x, y) for x, y in zip(xs, ys)]
            if pts and (int(e.get(70, "0") or 0) & 1):
                pts.append(pts[0])
            if len(pts) > 1:
                out.append(pts)
        elif et == "POLYLINE":
            pending_poly = []
        elif et == "VERTEX" and pending_poly is not None:
            pending_poly.append(_apply(t, e.getf(10), e.getf(20)))
        elif et == "SEQEND" and pending_poly is not None:
            if len(pending_poly) > 1:
                out.append(pending_poly)
            pending_poly = None
        elif et == "CIRCLE":
            out.append([_apply(t, x, y) for x, y in _arc_points(e.getf(10), e.getf(20), e.getf(40), 0, 360)])
        elif et == "ARC":
            out.append([_apply(t, x, y) for x, y in _arc_points(e.getf(10), e.getf(20), e.getf(40), e.getf(50), e.getf(51))])
        elif et in ("TEXT", "MTEXT", "ATTRIB") and texts is not None:
            x, y = _apply(t, e.getf(10), e.getf(20))
            texts.append((x, y, e))
        elif et == "INSERT" and depth < 8:
            name = e.get(2)
            if name in blocks:
                sub = _compose(t, _tf(e.getf(41, 1.0) or 1.0, e.getf(42, 1.0) or 1.0,
                                      e.getf(50), e.getf(10), e.getf(20)))
                polylines(blocks[name], blocks, sub, depth + 1, out, texts)
    return out


# ----------------------------------------------------------------------- text

_MTEXT_FMT = re.compile(r"\\[ACcFfHhLlOoQqTtWwKkSp][^;\\{}]*;?|[{}]")


def clean_text(e: Entity) -> str:
    raw = "".join(e.all(3)) + "".join(e.all(1)) if e.type == "MTEXT" else (e.get(1) or "")
    raw = re.sub(r"\\U\+([0-9A-Fa-f]{4})", lambda m: chr(int(m.group(1), 16)), raw)
    raw = raw.replace("\\P", "\n").replace("%%c", "Ø").replace("%%d", "°").replace("%%p", "±")
    if e.type == "MTEXT":
        raw = _MTEXT_FMT.sub("", raw)
    return raw.strip()


def in_window(x, y, w):
    return w is None or (w[0] <= x <= w[2] and w[1] <= y <= w[3])


# --------------------------------------------------------------------- render


def write_png(path: Path, width: int, height: int, pixels: bytearray) -> None:
    raw = b"".join(b"\x00" + bytes(pixels[y * width:(y + 1) * width]) for y in range(height))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)))
        f.write(chunk(b"IDAT", zlib.compress(raw, 6)))
        f.write(chunk(b"IEND", b""))


def extents(polys, trim=0.002):
    xs = sorted(x for p in polys for x, _ in p)
    ys = sorted(y for p in polys for _, y in p)
    if not xs:
        return None
    k = int(len(xs) * trim)
    return xs[k], ys[k], xs[-1 - k], ys[-1 - k]


def render(polys, out: Path, window=None, size=2400):
    w = window or extents(polys)
    if w is None:
        sys.exit("Nothing to draw.")
    x0, y0, x1, y1 = w
    span = max(x1 - x0, y1 - y0) or 1
    scale = (size - 20) / span
    width = int((x1 - x0) * scale) + 20
    height = int((y1 - y0) * scale) + 20
    px = bytearray([255]) * (width * height)

    def plot_line(ax, ay, bx, by):
        ax, ay = int((ax - x0) * scale) + 10, height - (int((ay - y0) * scale) + 10)
        bx, by = int((bx - x0) * scale) + 10, height - (int((by - y0) * scale) + 10)
        if (ax < 0 and bx < 0) or (ay < 0 and by < 0) or (ax >= width and bx >= width) or (ay >= height and by >= height):
            return
        dx, dy = abs(bx - ax), -abs(by - ay)
        sx, sy = (1 if ax < bx else -1), (1 if ay < by else -1)
        err = dx + dy
        for _ in range(dx - dy + 1):
            if 0 <= ax < width and 0 <= ay < height:
                px[ay * width + ax] = 0
            if ax == bx and ay == by:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                ax += sx
            if e2 <= dx:
                err += dx
                ay += sy

    for p in polys:
        for (ax, ay), (bx, by) in zip(p, p[1:]):
            plot_line(ax, ay, bx, by)
    write_png(out, width, height, px)
    print(f"written {out} ({width}x{height}px, window {x0:.1f},{y0:.1f} → {x1:.1f},{y1:.1f})")


# ----------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["summary", "text", "render", "frames"])
    ap.add_argument("dxf")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--window", nargs=4, type=float)
    ap.add_argument("--size", type=int, default=2400)
    args = ap.parse_args()

    layers, blocks, model = parse(Path(args.dxf))
    texts: list = []
    polys = polylines(model, blocks, texts=texts)

    if args.cmd == "summary":
        print(f"layers ({len(layers)}): {', '.join(layers)}")
        print(f"blocks with geometry: {len([b for b in blocks if not b.startswith('*')])}")
        print("model space entities:", dict(Counter(e.type for e in model).most_common()))
        print("inserted blocks:", dict(Counter(e.get(2) for e in model if e.type == "INSERT").most_common(25)))
        print(f"polylines after block expansion: {len(polys)}, texts: {len(texts)}")
        print("extents (trimmed):", extents(polys))
    elif args.cmd == "text":
        w = args.window
        rows = [(round(-y, 0), x, clean_text(e), e.get(8, ""), e.type) for x, y, e in texts if in_window(x, y, w)]
        for ny, x, txt, layer, et in sorted(rows):
            if txt:
                print(f"[{x:.0f},{-ny:.0f}] ({layer}) {txt}")
    elif args.cmd == "frames":
        counts = Counter(e.get(2) for e in model if e.type == "INSERT")
        frames = defaultdict(list)
        for e in model:
            if e.type == "INSERT" and counts[e.get(2)] <= 40:
                sub = polylines([e], blocks)
                ext = extents(sub, 0) if sub else None
                if ext and (ext[2] - ext[0]) * (ext[3] - ext[1]) > 0:
                    frames[e.get(2)].append(ext)
        big = sorted(((name, ext) for name, exts in frames.items() for ext in exts),
                      key=lambda ne: -(ne[1][2] - ne[1][0]) * (ne[1][3] - ne[1][1]))[:30]
        for name, (a, b, c, d) in big:
            print(f"{name}: window {a:.0f} {b:.0f} {c:.0f} {d:.0f}  ({c - a:.0f} x {d - b:.0f})")
    elif args.cmd == "render":
        if not args.out:
            sys.exit("render needs an output .png path")
        render(polys, Path(args.out), args.window, args.size)


if __name__ == "__main__":
    main()
