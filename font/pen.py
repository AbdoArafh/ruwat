"""A chisel pen in code: a flat nib of one width, held at one angle. Thick and thin come only from the direction of the movement.

Lengths are in dots, the calligrapher's measure. x grows to the right, y up, and the line is y = 0. A stroke is a list of points
(x, y) for the middle of the nib, (x, y, angle) where the hand turns the pen, or (x, y, angle, touch) where it lifts the pen to
write with its corner: touch is the part of the nib still on the paper. Tails end that way, in a point.
"""
import math
import numpy as np
from shapely.geometry import MultiPoint
from shapely.ops import unary_union

WIDTH, EDGE, ANGLE = .80, .24, 68   # the flat side of the nib, its thickness, and its slope in degrees


def smooth(points, steps=26):
    """A curve through all the points. The speed follows the distance, so that uneven points make no loops"""
    p = np.array([(x, y, w, a) for x, y, w, a in points], float)
    if len(p) == 2:
        t = np.linspace(0, 1, steps)[:, None]
        return p[0] + (p[1] - p[0]) * t
    d = np.maximum(np.hypot(*np.diff(p[:, :2], axis=0).T), 1e-3) ** .5
    k = np.concatenate([[0], np.cumsum(d)])
    s = np.diff(p, axis=0) / d[:, None]
    m = np.zeros_like(p)
    m[1:-1] = (s[:-1] * d[1:, None] + s[1:] * d[:-1, None]) / (d[1:] + d[:-1])[:, None]
    m[0], m[-1] = 1.5 * s[0] - m[1] / 2, 1.5 * s[-1] - m[-2] / 2
    out = []
    for i in range(len(d)):
        t = np.linspace(0, 1, steps)[:, None]
        out.append((2*t**3-3*t**2+1)*p[i] + (t**3-2*t**2+t)*d[i]*m[i] + (-2*t**3+3*t**2)*p[i+1] + (t**3-t**2)*d[i]*m[i+1])
    return np.concatenate(out)


def nib(x, y, angle, touch, size=1):
    """The mark of the nib standing still"""
    a, c = math.radians(angle), np.array([x, y])
    touch = min(1, max(.04, touch))
    u = np.array([math.cos(a), math.sin(a)]) * WIDTH * size * touch / 2
    v = np.array([-math.sin(a), math.cos(a)]) * EDGE * size * min(1, .25 + touch) / 2
    return [c + u + v, c + u - v, c - u - v, c - u + v]


def ink(strokes):
    """The shape of some strokes together. ('small', size, stroke) is written with a smaller pen"""
    parts = []
    for s in strokes:
        size = 1
        if s[0] == 'small':
            _, size, s = s
        points = [(*q, *(ANGLE, 1)[len(q) - 2:]) for q in s]
        n = [nib(x, y, a, t, size) for x, y, t, a in smooth([(x, y, t, a) for x, y, a, t in points], 40)]
        parts += [MultiPoint(a + b).convex_hull for a, b in zip(n, n[1:])]
    return unary_union(parts).buffer(.05, 12).buffer(-.09, 12).buffer(.04, 12)   # hardly rounded: how soft the ink is will be chosen at the end


def dot(x, y):
    """A short press, down to the right, with the pen turned so that the dot stands on its corner"""
    return [[(x - .19, y + .17, 48, .92), (x + .19, y - .17, 48, .92)]]


def two(x, y):
    return dot(x - .56, y - .04) + dot(x + .56, y + .04)


def three(x, y):
    return two(x, y) + dot(x + .02, y + .95)
