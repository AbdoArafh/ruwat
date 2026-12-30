#!/usr/bin/env python3
"""Redraw every page from the converted file and compare it with the PDF, colour by colour.

    python3 verify.py PDF_FOLDER MUSHAF_FILE [FIRST LAST STEP]

A page fails if either picture has clear ink where the other has none within one pixel (half a point).
"""
import sys, time
from multiprocessing import Pool

import cv2
import numpy as np
import pymupdf

from reader import Mushaf

ZOOM = 2
KERNEL = np.ones((3, 3), np.uint8)
folder, path = sys.argv[1:3]
mushaf, docs, paths = None, {}, {}


def picture(pix):
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3)


def lost(a, b):
    """Pixels with ink in a, in any colour channel, and none nearby in b."""
    return int(((a < 90) & (cv2.erode(b, KERNEL) > 200)).any(axis=2).sum())


def check(number):
    global mushaf
    if mushaf is None:
        mushaf = Mushaf(path)
        for i, (_, _, ops) in enumerate(mushaf.shapes):
            paths[i] = "".join(c + " ".join(f"{x} {y}" for x, y in p) for c, p in ops)
    failed = []
    for book, (w, h, box, letters) in mushaf.page(number).items():
        doc = docs.setdefault(book, pymupdf.open(f"{folder}/book{book}.pdf"))
        body = []
        for s, x, y, st in letters:
            size, stroke, rgb = mushaf.styles[st]
            k = size / 100 / mushaf.shapes[s][0]
            paint = f'fill="none" stroke="rgb{rgb}" stroke-width="{stroke / 100 / k:.2f}"' if stroke else f'fill="rgb{rgb}"'
            body.append(f'<path transform="matrix({k:.7f} 0 0 {-k:.7f} {x / 50} {y / 50})" {paint} d="{paths[s]}"/>')
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w / 50}" height="{h / 50}">{"".join(body)}</svg>'
        a = picture(doc[number - 1].get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), alpha=False))
        page = pymupdf.open(stream=svg.encode(), filetype="svg")[0]
        scale = pymupdf.Matrix(a.shape[1] / page.rect.width, a.shape[0] / page.rect.height)
        b = picture(page.get_pixmap(matrix=scale, alpha=False))
        x0, y0, x1, y1 = (int(v / 50 * ZOOM) for v in box)
        x1, y1 = min(x1, a.shape[1], b.shape[1]), min(y1, a.shape[0], b.shape[0])
        a, b = a[y0:y1, x0:x1], b[y0:y1, x0:x1]
        missing, extra = lost(a, b), lost(b, a)
        if missing or extra:
            failed.append((book, number, missing, extra))
    return failed


if __name__ == "__main__":
    first, last, step = map(int, sys.argv[3:6]) if len(sys.argv) > 3 else (1, 604, 1)
    pages, start, bad = range(first, last + 1, step), time.time(), 0
    with Pool() as pool:
        for n, failed in enumerate(pool.imap(check, pages), 1):
            for f in failed:
                bad += 1
                print("DIFFERENT book %d page %d: %d missing, %d extra" % f, flush=True)
            if n % 50 == 0:
                print(f"{n} of {len(pages)} page numbers, {time.time() - start:.0f}s", flush=True)
    print(f"{len(pages) * 20} pages compared, {bad} different, {time.time() - start:.0f}s")
    sys.exit(bad > 0)
