"""Corrects ayah numbers that are misprinted in the PDFs. Never touches the Quran text.

ayah_numbers.json lists every misprint: the surah, the right number, the printed number, and each
[book, page, x, y] where it stands. The digits put in are copied from a right number in the same mushaf.
Anything that is not exactly as listed stops the conversion.
"""
import json, pathlib

LIST = json.loads((pathlib.Path(__file__).parent / "ayah_numbers.json").read_text())
OPEN, CLOSE = bytes.fromhex(LIST["open"]), bytes.fromhex(LIST["close"])
DIGITS = {bytes.fromhex(k): str(v) for k, v in LIST["digits"].items()}


def markers(glyphs):
    """(first, last, number) for each ayah marker; the digits stand between first and last."""
    for i, g in enumerate(glyphs):
        if g[0] == OPEN:
            j = i + 1
            while j < len(glyphs) and glyphs[j][0] in DIGITS:
                j += 1
            if j > i + 1 and j < len(glyphs) and glyphs[j][0] == CLOSE:
                yield i, j, int("".join(DIGITS[g[0]] for g in glyphs[i + 1:j]))


def fix(books):
    models = {}  # (book, number): marker to copy from
    listed = {(b, p, x, y) for w in LIST["wrong"] for b, p, x, y in w["at"]}
    for book, pages in books.items():
        for p, (_, _, glyphs) in enumerate(pages, 1):
            for i, j, n in markers(glyphs):
                if (book, p, glyphs[i][1], glyphs[i][2]) not in listed:
                    models.setdefault((book, n), glyphs[i:j + 1])
    done = 0
    for w in LIST["wrong"]:
        for book, p, x, y in w["at"]:
            glyphs = books[book][p - 1][2]
            found = [m for m in markers(glyphs) if glyphs[m[0]][1:3] == (x, y)]
            assert found and all(m[2] == w["printed"] for m in found), ("not as listed", w, book, p)
            for i, j, _ in reversed(found):
                a, z, model = glyphs[i], glyphs[j], models[book, w["ayah"]]
                k = a[3] / model[0][3]
                shift = ((z[1] - a[1]) - (model[-1][1] - model[0][1]) * k) / 2  # keeps the digits centred
                glyphs[i + 1:j] = [(d[0], round(a[1] + shift + (d[1] - model[0][1]) * k), a[2] + round((d[2] - model[0][2]) * k), *a[3:])
                                   for d in model[1:-1]]
                done += 1
    print(done, "ayah numbers corrected")
