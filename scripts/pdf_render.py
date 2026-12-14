#!/usr/bin/env python3
"""Render vector drawings in a PDF page to PNG, with no system tools.

For CAD plots (drawings, diagrams) on machines without poppler or ghostscript.
Draws every stroked or filled path as lines, which is enough to read layouts,
schematics and text that the plotter converted to outlines. Embedded raster
images are shown as their bounding box. Real (font) text is not drawn; list it
with `words`.

Usage:
  pdf_render.py info  FILE.pdf
  pdf_render.py render FILE.pdf PAGE OUT.png [--width 2400] [--crop x0,y0,x1,y1]
  pdf_render.py words FILE.pdf PAGE [--crop x0,y0,x1,y1]

PAGE counts from 1. --crop takes fractions of the page (0..1, origin top-left),
e.g. --crop 0.5,0,1,0.5 is the top-right quarter. Render the whole sheet small
first, then crop into the parts that matter at a larger width.

Needs pypdf (pip install pypdf).
"""
import argparse
import re
import struct
import sys
import zlib

try:
    import pypdf
    from pypdf.generic import IndirectObject
except ImportError:  # pragma: no cover
    sys.exit("pdf_render.py needs pypdf: pip install pypdf")

TOKEN = re.compile(
    rb"%[^\r\n]*|"                      # comment
    rb"\((?:\\.|[^\\)])*\)|"            # literal string (no nesting; good enough)
    rb"<<|>>|<[0-9A-Fa-f\s]*>|"         # dict delimiters, hex string
    rb"\[|\]|"
    rb"/[^\s/\[\]()<>{}%]*|"            # name
    rb"[+-]?(?:\d+\.?\d*|\.\d+)|"       # number
    rb"[A-Za-z'\"*][A-Za-z0-9'\"*]*"     # operator
)
NUM0 = set(b"+-.0123456789")


def mul(a, b):
    """Multiply two PDF matrices [a b c d e f] (a then b)."""
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5])


def resolve(o):
    return o.get_object() if isinstance(o, IndirectObject) else o


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = bytearray(b"\xff") * (w * h)

    def line(self, x0, y0, x1, y1):
        w, h, px = self.w, self.h, self.px
        if (x0 < 0 and x1 < 0) or (y0 < 0 and y1 < 0) or (x0 >= w and x1 >= w) or (y0 >= h and y1 >= h):
            return
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        if dx > 20000 or -dy > 20000:
            return
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            if 0 <= x0 < w and 0 <= y0 < h:
                px[y0 * w + x0] = 0
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def png(self, path):
        raw = b"".join(b"\x00" + bytes(self.px[y * self.w:(y + 1) * self.w]) for y in range(self.h))

        def chunk(t, d):
            c = t + d
            return struct.pack(">I", len(d)) + c + struct.pack(">I", zlib.crc32(c) & 0xffffffff)

        with open(path, "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n")
            f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", self.w, self.h, 8, 0, 0, 0, 0)))
            f.write(chunk(b"IDAT", zlib.compress(raw, 6)))
            f.write(chunk(b"IEND", b""))


def page_box(page):
    mb = page.mediabox
    return float(mb.left), float(mb.bottom), float(mb.right), float(mb.top)


def render(page, out, width, crop):
    x0, y0, x1, y1 = page_box(page)
    pw, ph = x1 - x0, y1 - y0
    rot = int(page.get("/Rotate", 0) or 0) % 360
    cx0, cy0, cx1, cy1 = crop
    # device space: page rotated as displayed, origin top-left, in points
    if rot in (90, 270):
        dw, dh = ph, pw
    else:
        dw, dh = pw, ph
    vx0, vy0 = cx0 * dw, cy0 * dh
    vw, vh = (cx1 - cx0) * dw, (cy1 - cy0) * dh
    scale = width / vw
    W, H = int(width), max(1, int(vh * scale))
    if W * H > 60_000_000:
        sys.exit("output too large; lower --width or crop")
    cv = Canvas(W, H)

    def to_dev(x, y):
        x -= x0
        y -= y0
        if rot == 0:
            dx, dy = x, ph - y
        elif rot == 90:
            dx, dy = y, x
        elif rot == 180:
            dx, dy = pw - x, y
        else:
            dx, dy = ph - y, pw - x
        return (dx - vx0) * scale, (dy - vy0) * scale

    stats = {"segments": 0, "images": 0, "forms": 0}

    def run(data, resources, ctm, depth=0):
        stack, gs_stack = [], []
        path, cur, start = [], None, None
        tokens = TOKEN.findall(data)
        i = 0
        n = len(tokens)
        while i < n:
            t = tokens[i]
            i += 1
            c = t[:1]
            if t[0] in NUM0:
                try:
                    stack.append(float(t))
                except ValueError:
                    stack.append(0.0)
                continue
            if c == b"/":
                stack.append(t)
                continue
            if c in (b"(", b"<", b"[", b"]", b">", b"%"):
                stack.append(t)
                continue
            op = t
            if op == b"BI":  # inline image: skip to EI
                while i < n and tokens[i] != b"EI":
                    i += 1
                i += 1
                stack = []
                continue
            if op == b"cm" and len(stack) >= 6:
                ctm = mul(tuple(stack[-6:]), ctm)
            elif op == b"q":
                gs_stack.append(ctm)
            elif op == b"Q":
                if gs_stack:
                    ctm = gs_stack.pop()
            elif op == b"m" and len(stack) >= 2:
                cur = start = (stack[-2], stack[-1])
                path.append([cur])
            elif op == b"l" and len(stack) >= 2 and path:
                cur = (stack[-2], stack[-1])
                path[-1].append(cur)
            elif op in (b"c", b"v", b"y") and path and cur:
                if op == b"c" and len(stack) >= 6:
                    p1, p2, p3 = (stack[-6], stack[-5]), (stack[-4], stack[-3]), (stack[-2], stack[-1])
                elif op == b"v" and len(stack) >= 4:
                    p1, p2, p3 = cur, (stack[-4], stack[-3]), (stack[-2], stack[-1])
                elif op == b"y" and len(stack) >= 4:
                    p1, p2, p3 = (stack[-4], stack[-3]), (stack[-2], stack[-1]), (stack[-2], stack[-1])
                else:
                    stack = []
                    continue
                p0 = cur
                for k in range(1, 7):
                    s = k / 6
                    a, b_, c_, d = (1 - s) ** 3, 3 * s * (1 - s) ** 2, 3 * s * s * (1 - s), s ** 3
                    path[-1].append((a * p0[0] + b_ * p1[0] + c_ * p2[0] + d * p3[0],
                                     a * p0[1] + b_ * p1[1] + c_ * p2[1] + d * p3[1]))
                cur = p3
            elif op == b"re" and len(stack) >= 4:
                x, y, w, h = stack[-4:]
                path.append([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)])
                cur = start = (x, y)
            elif op == b"h" and path and start:
                path[-1].append(path[-1][0])
            elif op in (b"S", b"s", b"f", b"F", b"f*", b"B", b"B*", b"b", b"b*"):
                a, b_, c_, d, e, f_ = ctm
                for sub in path:
                    if op in (b"s", b"b", b"b*") and sub:
                        sub = sub + [sub[0]]
                    prev = None
                    for (x, y) in sub:
                        X, Y = to_dev(a * x + c_ * y + e, b_ * x + d * y + f_)
                        if prev is not None:
                            cv.line(prev[0], prev[1], X, Y)
                            stats["segments"] += 1
                        prev = (X, Y)
                path, cur = [], None
            elif op == b"n":
                path, cur = [], None
            elif op == b"Do" and stack and depth < 8:
                name = stack[-1].decode("latin-1")
                xobjs = resolve(resources.get("/XObject", {})) if resources else {}
                xo = resolve(xobjs.get(name)) if xobjs else None
                if xo is not None:
                    st = xo.get("/Subtype")
                    if st == "/Form":
                        stats["forms"] += 1
                        m = tuple(float(v) for v in xo.get("/Matrix", [1, 0, 0, 1, 0, 0]))
                        res = resolve(xo.get("/Resources")) or resources
                        run(xo.get_data(), res, mul(m, ctm), depth + 1)
                    elif st == "/Image":
                        stats["images"] += 1
                        a, b_, c_, d, e, f_ = ctm
                        pts = [to_dev(a * x + c_ * y + e, b_ * x + d * y + f_) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1), (0, 0))]
                        for p, q_ in zip(pts, pts[1:]):
                            cv.line(p[0], p[1], q_[0], q_[1])
            stack = []

    res = resolve(page.get("/Resources"))
    contents = page.get_contents()
    data = contents.get_data() if contents is not None else b""
    run(data, res, (1, 0, 0, 1, 0, 0))
    cv.png(out)
    print(f"wrote {out} ({W}x{H}); segments {stats['segments']}, forms {stats['forms']}, images {stats['images']}")


def words(page, crop):
    x0, y0, x1, y1 = page_box(page)
    pw, ph = x1 - x0, y1 - y0
    out = []

    def visit(text, cm, tm, fd, fs):
        t = text.strip()
        if not t:
            return
        m = mul(tm, cm)
        fx, fy = (m[4] - x0) / pw, 1 - (m[5] - y0) / ph
        if crop[0] <= fx <= crop[2] and crop[1] <= fy <= crop[3]:
            out.append((round(fy, 3), round(fx, 3), t))

    page.extract_text(visitor_text=visit)
    for fy, fx, t in sorted(out):
        print(f"{fx:.3f},{fy:.3f}\t{t}")
    print(f"({len(out)} text runs; x,y as fractions of the unrotated page, origin top-left)", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["info", "render", "words"])
    ap.add_argument("pdf")
    ap.add_argument("page", nargs="?", type=int, default=1)
    ap.add_argument("out", nargs="?")
    ap.add_argument("--width", type=int, default=2400)
    ap.add_argument("--crop", default="0,0,1,1")
    a = ap.parse_args()
    r = pypdf.PdfReader(a.pdf)
    if a.cmd == "info":
        for k, p in enumerate(r.pages, 1):
            bx = page_box(p)
            print(f"page {k}: {bx[2]-bx[0]:.0f} x {bx[3]-bx[1]:.0f} pt, rotate {p.get('/Rotate', 0)}")
        return
    crop = tuple(float(v) for v in a.crop.split(","))
    page = r.pages[a.page - 1]
    if a.cmd == "render":
        if not a.out:
            sys.exit("render needs OUT.png")
        render(page, a.out, a.width, crop)
    else:
        words(page, crop)


if __name__ == "__main__":
    main()
