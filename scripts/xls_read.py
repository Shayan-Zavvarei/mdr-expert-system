#!/usr/bin/env python3
"""Read old Excel .xls (BIFF8) files without xlrd: print every non-empty cell.

Usage:
  python3 scripts/xls_read.py FILE.xls            # all sheets, "Sheet!A1 = value"
  python3 scripts/xls_read.py FILE.xls --sheet 2  # one sheet (1-based)

Covers the cell kinds a calculation sheet uses: text (SST/LABEL), numbers
(NUMBER, RK, MULRK) and formula results. Formulas are shown by their cached
value only. Pure Python, standard library.
"""
import struct
import sys


def ole_stream(data, want=("Workbook", "Book")):
    if data[:8] != b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        raise ValueError("not an OLE2 file")
    ssz = 1 << struct.unpack_from("<H", data, 30)[0]
    mssz = 1 << struct.unpack_from("<H", data, 32)[0]
    nfat, dir0, = struct.unpack_from("<I", data, 44)[0], struct.unpack_from("<i", data, 48)[0]
    mini_cut = struct.unpack_from("<I", data, 56)[0]
    mfat0, nmfat = struct.unpack_from("<iI", data, 60)
    difat0, ndifat = struct.unpack_from("<iI", data, 68)

    def sec(i):
        o = 512 + i * ssz
        return data[o:o + ssz]

    difat = list(struct.unpack_from("<109i", data, 76))
    d = difat0
    for _ in range(ndifat):
        if d < 0:
            break
        s = sec(d)
        vals = struct.unpack("<%di" % (ssz // 4), s)
        difat += vals[:-1]
        d = vals[-1]
    fat = []
    for f in difat[:nfat]:
        if f >= 0:
            fat += struct.unpack("<%di" % (ssz // 4), sec(f))

    def chain(start, table):
        out, seen = [], set()
        while start >= 0 and start not in seen and start < len(table):
            seen.add(start)
            out.append(start)
            start = table[start]
        return out

    def read(start, size=None):
        b = b"".join(sec(i) for i in chain(start, fat))
        return b if size is None else b[:size]

    dirs = read(dir0)
    entries = []
    for k in range(len(dirs) // 128):
        e = dirs[k * 128:(k + 1) * 128]
        nl = struct.unpack_from("<H", e, 64)[0]
        name = e[:max(nl - 2, 0)].decode("utf-16-le", "ignore")
        typ = e[66]
        start, size = struct.unpack_from("<iI", e, 116)
        entries.append((name, typ, start, size))
    root = entries[0]
    for name, typ, start, size in entries:
        if typ == 2 and name in want:
            if size >= mini_cut:
                return read(start, size)
            mfat = []
            for i in chain(mfat0, fat):
                mfat += struct.unpack("<%di" % (ssz // 4), sec(i))
            ministream = read(root[2], root[3])
            return b"".join(ministream[i * mssz:(i + 1) * mssz]
                            for i in chain(start, mfat))[:size]
    raise ValueError("no Workbook stream")


def rk(v):
    x = (struct.unpack("<d", struct.pack("<Q", (v & 0xFFFFFFFC) << 32))[0]
         if not v & 2 else float(v >> 2 if v < 2**31 else (v >> 2) - (1 << 30)))
    return x / 100 if v & 1 else x


def colname(c):
    s = ""
    c += 1
    while c:
        c, r = divmod(c - 1, 26)
        s = chr(65 + r) + s
    return s


def unistr(buf, pos, nchars=None, lenbytes=2):
    """Read an XLUnicodeString; return (text, new_pos). Ignores rich/ext runs data."""
    if nchars is None:
        nchars = struct.unpack_from("<H" if lenbytes == 2 else "<B", buf, pos)[0]
        pos += lenbytes
    flags = buf[pos]
    pos += 1
    runs = ext = 0
    if flags & 8:
        runs = struct.unpack_from("<H", buf, pos)[0]
        pos += 2
    if flags & 4:
        ext = struct.unpack_from("<I", buf, pos)[0]
        pos += 4
    if flags & 1:
        t = buf[pos:pos + 2 * nchars].decode("utf-16-le", "ignore")
        pos += 2 * nchars
    else:
        t = buf[pos:pos + nchars].decode("latin-1")
        pos += nchars
    return t, pos + 4 * runs + ext


def parse(wb):
    recs = []
    p = 0
    while p + 4 <= len(wb):
        rid, ln = struct.unpack_from("<HH", wb, p)
        recs.append((rid, wb[p + 4:p + 4 + ln]))
        p += 4 + ln
    sheets, sst, cells = [], [], {}
    i = 0
    cur = -1
    while i < len(recs):
        rid, d = recs[i]
        if rid == 0x0085:  # BOUNDSHEET
            nl = d[6]
            name = (d[8:8 + 2 * nl].decode("utf-16-le", "ignore") if d[7] & 1
                    else d[8:8 + nl].decode("latin-1"))
            sheets.append(name)
        elif rid == 0x00FC:  # SST (+CONTINUE); approximate across continues
            buf = d
            j = i + 1
            while j < len(recs) and recs[j][0] == 0x003C:
                c = recs[j][1]
                buf += c[1:] if c[:1] in (b"\x00", b"\x01") else c
                j += 1
            n = struct.unpack_from("<I", buf, 4)[0]
            pos = 8
            for _ in range(n):
                if pos >= len(buf):
                    break
                try:
                    t, pos = unistr(buf, pos)
                except Exception:
                    break
                sst.append(t)
        elif rid == 0x0809:  # BOF
            if struct.unpack_from("<H", d, 2)[0] == 0x0010:
                cur += 1
        elif cur >= 0 and rid in (0x00FD, 0x0203, 0x027E, 0x00BD, 0x0006, 0x0204):
            r, c = struct.unpack_from("<HH", d, 0)
            if rid == 0x00FD:
                k = struct.unpack_from("<I", d, 6)[0]
                v = sst[k] if k < len(sst) else "?"
            elif rid == 0x0203:
                v = struct.unpack_from("<d", d, 6)[0]
            elif rid == 0x027E:
                v = rk(struct.unpack_from("<I", d, 6)[0])
            elif rid == 0x0204:
                v, _ = unistr(d, 6)
            elif rid == 0x00BD:
                last = struct.unpack_from("<H", d, len(d) - 2)[0]
                for k, cc in enumerate(range(c, last + 1)):
                    cells[(cur, r, cc)] = rk(struct.unpack_from("<I", d, 4 + 6 * k + 2)[0])
                i += 1
                continue
            else:  # FORMULA cached result
                raw = d[6:14]
                if raw[6:8] == b"\xff\xff":
                    kind = raw[0]
                    if kind == 0 and i + 1 < len(recs) and recs[i + 1][0] == 0x0207:
                        v, _ = unistr(recs[i + 1][1], 0)
                    elif kind == 1:
                        v = bool(raw[2])
                    elif kind == 2:
                        v = "#ERR"
                    else:
                        v = ""
                else:
                    v = struct.unpack("<d", raw)[0]
            cells[(cur, r, c)] = v
        i += 1
    return sheets, cells


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    only = None
    if "--sheet" in args:
        k = args.index("--sheet")
        only = int(args[k + 1]) - 1
        del args[k:k + 2]
    sheets, cells = parse(ole_stream(open(args[0], "rb").read()))
    for (s, r, c) in sorted(cells):
        if only is not None and s != only:
            continue
        v = cells[(s, r, c)]
        if v == "" or v is None:
            continue
        if isinstance(v, float):
            v = ("%.6g" % v)
        name = sheets[s] if s < len(sheets) else str(s + 1)
        print("%s!%s%d = %s" % (name, colname(c), r + 1, v))
    return 0


if __name__ == "__main__":
    sys.exit(main())
