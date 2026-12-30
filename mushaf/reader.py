"""Reads the mushaf file. Written separately from convert.py so it can check it."""
import struct, zlib


class Mushaf:
    def __init__(self, path):
        self.data = d = open(path, "rb").read()
        assert d[:4] == b"TQM1"
        n, self.page_count = struct.unpack_from("<HH", d, 4)
        self.books = list(d[8:8 + n])
        self.offsets = struct.unpack_from(f"<{self.page_count + 2}I", d, 8 + n)
        self.raw, self.at = zlib.decompress(self._block(0)), 0
        self.shapes = []
        for _ in range(self._int()):
            units, advance = self._int(), self._signed()
            count = self._int()
            codes = self.raw[self.at:self.at + count].decode()
            self.at += count
            x = y = 0
            ops = []
            for c in codes:
                pts = []
                for _ in range({"M": 1, "L": 1, "Q": 2, "C": 3, "Z": 0}[c]):
                    x += self._signed()
                    y += self._signed()
                    pts.append((x, y))
                ops.append((c, pts))
            self.shapes.append((units * 2, advance, ops))  # coordinates are doubled in the file
        self.styles = []
        for _ in range(self._int()):
            size, stroke = self._int(), self._int()
            self.styles.append((size, stroke, tuple(self.raw[self.at:self.at + 3])))
            self.at += 3

    def _block(self, i):
        return self.data[self.offsets[i]:self.offsets[i + 1]]

    def _int(self):
        n = shift = 0
        while True:
            b = self.raw[self.at]
            self.at += 1
            n |= (b & 127) << shift
            if b < 128:
                return n
            shift += 7

    def _signed(self):
        n = self._int()
        return n >> 1 if n & 1 == 0 else -(n + 1 >> 1)

    def page(self, number):
        """{book: (width, height, crop box, [(shape, x, y, style)])} in 1/50 point."""
        self.raw, self.at = zlib.decompress(self._block(number)), 0
        n = len(self.books)
        lengths = [[self._int() for _ in range(n)] for _ in range(5)]
        starts, at = [], self.at
        for kind in lengths:
            row = []
            for size in kind:
                row.append(at)
                at += size
            starts.append(row)
        assert at == len(self.raw)
        result = {}
        for i, book in enumerate(self.books):
            self.at = starts[0][i]
            w, h, *box, count = [self._int() for _ in range(7)]
            ids = struct.unpack_from(f"<{count}H", self.raw, starts[1][i])
            self.at = starts[2][i]
            dx = [self._signed() for _ in range(count)]
            self.at = starts[3][i]
            dy = [self._signed() for _ in range(count)]
            self.at, style = starts[4][i], []
            while len(style) < count:
                run = self._int()
                style += [self._int()] * run
            x = y = advance = size = 0
            letters = []
            for s, a, b, st in zip(ids, dx, dy, style):
                x += (advance * size * 50 + 50000) // 100000 + a
                y += b
                advance, size = self.shapes[s][1], self.styles[st][0]
                letters.append((s, x, y, st))
            result[book] = w, h, box, letters
        return result
