"""Draws all the letters, and the name of the app, in sheet.png, to look at them. Needs numpy, shapely and opencv-python."""
import cv2
import numpy as np
from shapely import affinity
from shapely.ops import unary_union

from letters import L, ORDER
from pen import ink

A = 4   # drawn this many times larger, then made smaller


def paint(shape, w, h, place, line=None):
    im = np.full((h * A, w * A), 255, np.uint8)
    if line:
        cv2.line(im, (0, line * A), (w * A, line * A), 232, A)
    for p in getattr(shape, 'geoms', [shape]):
        cv2.fillPoly(im, [np.array([[v * A for v in place(x, y)] for x, y in r.coords]).round().astype(np.int32) for r in (p.exterior, *p.interiors)], 15)
    return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)


def letter(name, z=30, w=300, h=370, base=215):
    g = ink(L[name])
    middle = w / 2 - (g.bounds[0] + g.bounds[2]) / 2 * z
    return paint(g, w, h, lambda x, y: (middle + x * z, base - y * z), base)


def word(names, gap, z, w, h):
    """Letters that do not join, one after the other"""
    x, parts = 0, []
    for n in names:
        g = ink(L[n])
        parts.append(affinity.translate(g, x - g.bounds[2], 0))
        x = parts[-1].bounds[0] - gap
    g = unary_union(parts)
    x0, y0, x1, y1 = g.bounds
    return paint(g, w, h, lambda x, y: (w / 2 + (x - (x0 + x1) / 2) * z, h / 2 - (y - (y0 + y1) / 2) * z))


rows, cols = [letter(n) for n in ORDER], 8
rows += [rows[0] * 0 + 255] * (-len(rows) % cols)
rows = [np.hstack(rows[i:i + cols][::-1]) for i in range(0, len(rows), cols)]
sheet = np.vstack(rows + [word(('ra', 'waw', 'alif', 'taa'), .3, 42, 300 * cols, 420)])
cv2.imwrite('sheet.png', cv2.resize(sheet, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
