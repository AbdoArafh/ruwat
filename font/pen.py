#!/usr/bin/env python3
"""A reed pen in code. A letter is the path of the pen, not an outline: the outline is the ink that the nib leaves.

Lengths are in dots: 1 is the width of the nib, and the calligrapher's dot. x grows to the right, y up, and the line is y = 0.
A stroke is a list of (x, y, width, angle): where the middle of the nib is, how wide the nib is there, and the angle of its edge
in degrees. 125 is the resting angle: thick when it moves down to the left, thin when it moves up to the left.
"""
import math
import numpy as np
from shapely.geometry import MultiPoint, Point
from shapely.ops import unary_union

THICK = .34   # the nib is a little thick, so a stroke never vanishes
REST = 125
LIGHT = .86   # how wide the nib is in letters, beside the dots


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


def nib(x, y, w, a, square=False):
    """The ink of the nib standing still. A cut reed is worn round at its corners, and only a dot is pressed square"""
    a = math.radians(a)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    w, t, c = max(w, .02) / 2, THICK * min(1, max(w, .1)) / 2, np.array([x, y])
    if square:
        return [c + u*w*p + v*t*q for p, q in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    return [c + u*w*math.cos(k) + v*t*math.sin(k) for k in np.linspace(0, 2*math.pi, 20, endpoint=False)]


def ink(strokes):
    """The shape of some strokes together"""
    parts = []
    for s in strokes:
        square = len(s) == 2
        n = [nib(q[0], q[1], q[2] * (1 if square else LIGHT), q[3], square) for q in smooth([(q + (1, REST))[:4] if len(q) == 2 else (q + (REST,))[:4] for q in s])]
        parts += [MultiPoint(a + b).convex_hull for a, b in zip(n, n[1:])]
    g = unary_union(parts)
    return g.buffer(.05, 12).buffer(-.1, 12).buffer(.05, 12)   # the ink rounds the corners a little


def dot(x, y, w=1.02):
    return [[(x+.33, y+.25, w, REST), (x-.33, y-.25, w, REST)]]
