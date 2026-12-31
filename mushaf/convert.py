#!/usr/bin/env python3
"""Convert the mushaf PDFs into one compact file. Format: see FORMAT.md.

    python3 convert.py PDF_FOLDER OUTPUT_FILE
"""
import collections, hashlib, io, json, logging, pathlib, struct, sys, zlib
from multiprocessing import Pool

import pymupdf
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

import ayah_numbers
import marks

logging.disable(logging.CRITICAL)  # fontTools warns about odd dates in every font

BOOKS = [b for b in range(1, 22) if b != 20]  # 20 (Ishaq) is the same mushaf as 19 (Idris)
PAGES = 604
GRID = 50  # positions are stored in 1/50 of a point
MAGIC = b"TQM1"
NUMBERS = pathlib.Path(__file__).with_name("numbers.json")  # the number of every shape and style, so that a correction leaves the other pages as they are


def varint(n, out):
    while n > 127:
        out.append(n & 127 | 128)
        n >>= 7
    out.append(n)


def zigzag(n, out):
    varint(n << 1 if n >= 0 else (-n << 1) - 1, out)


def outline(tt, glyphs, name):
    """A glyph as (units per em, bounds, operations). Coordinates are doubled so midpoints stay whole."""
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    ops = []
    for op, pts in pen.value:
        if op == "qCurveTo":
            if pts[-1] is None:
                raise ValueError("contour without on-curve points")
            for i in range(len(pts) - 1):
                c = pts[i]
                if i == len(pts) - 2:
                    end = (pts[-1][0] * 2, pts[-1][1] * 2)
                else:
                    end = (c[0] + pts[i + 1][0], c[1] + pts[i + 1][1])
                ops.append(("Q", (c[0] * 2, c[1] * 2), end))
        elif op == "curveTo":
            if len(pts) != 3:
                raise ValueError("unexpected cubic curve")
            ops.append(("C", *[(x * 2, y * 2) for x, y in pts]))
        elif op in ("moveTo", "lineTo"):
            ops.append((op[0].upper(), (pts[0][0] * 2, pts[0][1] * 2)))
        elif op in ("closePath", "endPath"):
            ops.append(("Z",))
        else:
            raise ValueError(op)
    if not any(o[0] != "Z" and o[0] != "M" for o in ops):
        return None
    ops = tuple(tuple(tuple(round(v) for v in p) if isinstance(p, tuple) else p for p in o) for o in ops)
    xs = [p[0] for o in ops for p in o[1:]]
    ys = [p[1] for o in ops for p in o[1:]]
    return tt["head"].unitsPerEm, (min(xs) / 2, min(ys) / 2, max(xs) / 2, max(ys) / 2), ops


class Fonts:
    """Letter shapes by embedded font, because one PDF can hold two versions of a letter."""

    def __init__(self, doc):
        self.doc, self.fonts, self.glyphs = doc, {}, {}

    def on_page(self, index):
        found = collections.defaultdict(list)
        for f in self.doc.get_page_fonts(index):
            found[f[4] and f[3].split("+")[-1]].append(f[0])
        return found

    def shape(self, xref, gid):
        key = xref, gid
        if key not in self.glyphs:
            if xref not in self.fonts:
                try:
                    tt = TTFont(io.BytesIO(self.doc.extract_font(xref)[3]))
                    self.fonts[xref] = tt, tt.getGlyphSet(), tt.getGlyphOrder()
                except Exception:
                    self.fonts[xref] = None
            font = self.fonts[xref]
            if font is None or gid >= len(font[2]):
                self.glyphs[key] = None
            else:
                self.glyphs[key] = outline(font[0], font[1], font[2][gid])
        return self.glyphs[key]


def crop_box(page):
    """The first real crop. Some pages start with one that is just the whole page."""
    for d in page.get_drawings(extended=True):
        s = d.get("scissor")
        if d["type"] == "clip" and s and s.y1 > s.y0 and s.x1 > s.x0:
            s = s & page.rect
            if s.get_area() < page.rect.get_area() * 0.995:
                return s
    return page.rect


def read_part(job):
    folder, book, first, last = job
    doc = pymupdf.open(f"{folder}/book{book}.pdf")
    assert len(doc) == PAGES, f"book {book} has {len(doc)} pages"
    fonts, shapes, pages, notes = Fonts(doc), {}, [], []
    ids = {}
    for index in range(first, last):
        page = doc[index]
        crop = crop_box(page)
        on_page = fonts.on_page(index)
        glyphs = []
        for span in page.get_texttrace():
            color = span["color"]
            if len(color) != 3:
                color = (color[0],) * 3
            rgb = tuple(round(c * 255) for c in color)
            size = round(span["size"] * 100)
            if span["type"] not in (0, 1):
                continue  # invisible text
            # Some letters are drawn twice, filled and then outlined, to look bolder.
            stroke = max(1, round(span["linewidth"] * 100)) if span["type"] == 1 else 0
            name = span["font"].split("+")[-1]
            for _, gid, (x, y), _ in span["chars"]:
                options = []
                for xref in on_page.get(name, ()):
                    s = fonts.shape(xref, gid)
                    if s and s not in options:
                        options.append(s)
                if not options:
                    continue
                units, (x0, y0, x1, y1), ops = options[0]
                k = size / 100 / units
                if x + x1 * k <= crop.x0 or x + x0 * k >= crop.x1 or y - y0 * k <= crop.y0 or y - y1 * k >= crop.y1:
                    continue  # outside the crop box
                if len(options) > 1:
                    notes.append(f"book {book} page {index + 1}: {len(options)} versions of {name} {gid}")
                if span["dir"] != (1.0, 0.0) or span["opacity"] != 1:
                    notes.append(f"book {book} page {index + 1}: unusual drawing of {name} {gid}")
                key = ids.get((units, ops))
                if key is None:
                    key = ids[units, ops] = hashlib.md5(repr((units, ops)).encode()).digest()
                    shapes[key] = units, ops
                glyphs.append((key, round(x * GRID), round(y * GRID), size, rgb, stroke))
        box = tuple(round(v * GRID) for v in crop)
        pages.append(((round(page.rect.width * GRID), round(page.rect.height * GRID)), box, glyphs))
    return book, first, shapes, pages, notes


def predict(x, advance, size):
    """Where the next letter starts, in whole numbers so every reader gets the same answer."""
    return x + (advance * size * GRID + 50000) // 100000


def main(folder, target):
    step = PAGES // 4
    jobs = [(folder, b, s, min(s + step, PAGES)) for b in BOOKS for s in range(0, PAGES, step)]
    shapes, books, notes = {}, {b: [None] * PAGES for b in BOOKS}, []
    with Pool() as pool:
        for book, first, found, pages, said in pool.imap_unordered(read_part, jobs):
            shapes.update(found)
            books[book][first:first + len(pages)] = pages
            notes += said
    for note in notes[:20]:
        print("NOTE", note)
    print(len(notes), "notes")

    ayah_numbers.fix(books)
    marks.fix(books)

    use = collections.Counter(g[0] for pages in books.values() for p in pages for g in p[2])
    fixed = json.loads(NUMBERS.read_text()) if NUMBERS.exists() else {"shapes": [], "styles": []}
    known = [bytes.fromhex(k) for k, _ in fixed["shapes"]]
    order = known + [k for k, _ in sorted(use.items(), key=lambda kv: (-kv[1], kv[0])) if k not in set(known)]
    number = {k: i for i, k in enumerate(order)}
    styles = collections.Counter(g[3:] for pages in books.values() for p in pages for g in p[2])
    known = [(size, tuple(rgb), stroke) for size, rgb, stroke in fixed["styles"]]
    style_order = known + [s for s, _ in sorted(styles.items(), key=lambda kv: (-kv[1], kv[0])) if s not in known]
    style_number = {s: i for i, s in enumerate(style_order)}

    gaps = [collections.Counter() for _ in order]
    for pages in books.values():
        for _, _, glyphs in pages:
            for a, b in zip(glyphs, glyphs[1:]):
                if a[2] == b[2]:
                    gaps[number[a[0]]][round((b[1] - a[1]) * 100000 / GRID / a[3])] += 1
    advances = [min(g.items(), key=lambda kv: (-kv[1], kv[0]))[0] if g else 0 for g in gaps]
    advances[:len(fixed["shapes"])] = [a for _, a in fixed["shapes"]]
    lists = [json.dumps(list(l)) for l in ([k.hex(), a] for k, a in zip(order, advances))], [json.dumps(s) for s in style_order]
    NUMBERS.write_text('{"shapes": [\n%s\n],\n"styles": [\n%s\n]}\n' % tuple(",\n".join(l) for l in lists))

    head = bytearray()
    varint(len(order), head)
    for key, advance in zip(order, advances):
        units, ops = shapes[key]
        varint(units, head)
        zigzag(advance, head)
        varint(len(ops), head)
        head += "".join(o[0] for o in ops).encode()
        px = py = 0
        for o in ops:
            for x, y in o[1:]:
                zigzag(x - px, head)
                zigzag(y - py, head)
                px, py = x, y
    varint(len(style_order), head)
    for size, (r, g, b), stroke in style_order:
        varint(size, head)
        varint(stroke, head)
        head += bytes((r, g, b))
    blocks = [zlib.compress(bytes(head), 9)]

    for index in range(PAGES):
        # Same kind of data side by side for all books, because that compresses best.
        kinds = [[], [], [], [], []]
        for book in BOOKS:
            (w, h), box, glyphs = books[book][index]
            info, ids, xs, ys, runs = (bytearray() for _ in range(5))
            varint(w, info)
            varint(h, info)
            for v in box:
                varint(v, info)
            varint(len(glyphs), info)
            x = y = advance = size = 0
            style, count = None, 0
            for key, gx, gy, gsize, rgb, stroke in glyphs:
                n = number[key]
                ids += struct.pack("<H", n)
                guess = predict(x, advance, size)
                zigzag(gx - guess, xs)
                zigzag(gy - y, ys)
                x, y, advance, size = gx, gy, advances[n], gsize
                s = style_number[gsize, rgb, stroke]
                if s != style:
                    if count:
                        varint(count, runs)
                        varint(style, runs)
                    style, count = s, 0
                count += 1
            if count:
                varint(count, runs)
                varint(style, runs)
            for kind, data in zip(kinds, (info, ids, xs, ys, runs)):
                kind.append(bytes(data))
        raw = bytearray()
        for kind in kinds:
            for data in kind:
                varint(len(data), raw)
        for kind in kinds:
            raw += b"".join(kind)
        blocks.append(zlib.compress(bytes(raw), 9))

    out = bytearray(MAGIC + struct.pack("<HH", len(BOOKS), PAGES))
    out += bytes(BOOKS)
    offset = len(out) + 4 * (len(blocks) + 1)
    for block in blocks:
        out += struct.pack("<I", offset)
        offset += len(block)
    out += struct.pack("<I", offset)
    for block in blocks:
        out += block
    open(target, "wb").write(out)
    print(f"{len(order)} shapes, {len(style_order)} styles, {sum(use.values())} letters, {len(out) / 1e6:.2f} MB")
    print("sha256", hashlib.sha256(out).hexdigest())


if __name__ == "__main__":
    main(*sys.argv[1:])
