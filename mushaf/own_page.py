#!/usr/bin/env python3
"""Trial of our own mushaf (stage 8): pages where every word has one fixed place for all riwayat.

    pip install uharfbuzz
    python3 own_page.py FONT TEXT_FOLDER OUTPUT.json hafs shubah

FONT is oldmadina.ttf of github.com/DigitalKhatt/oldmadinafont (SIL Open Font License 1.1). TEXT_FOLDER holds one published text for each
riwayah ({book}.json). Words are only drawn, never changed. own_lines.json says which word begins each line.
"""
import difflib, json, pathlib, re, sys
import uharfbuzz as hb

font_file, folder, output, *books = sys.argv[1:]
font = hb.Font(hb.Face(hb.Blob.from_file_path(font_file)))
EM = font.face.upem
CIRCLE = font.get_nominal_glyph(0x25CC)   # drawn under a mark that finds no letter
WIDTH = 16.35 * EM   # a line, in sizes of the letters
LEAST, WISH = 0.10 * EM, 0.20 * EM   # the space between two words: never less, and stretch letters while it is more
LONG = {"ن": 5, "ب": 4, "ت": 4, "ث": 4, "ف": 4, "ك": 5, "س": 3, "ش": 3, "ص": 3, "ض": 3, "ي": 3, "ى": 3}   # last letters that can be long
MARK = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06dc\u06df-\u06e8\u06ea-\u06ed\u08c9-\u08ff]")
JOINS = set("بتثسشصضطظعغفقمنهيئ")   # letters that join the next one
CROWDED = "\u0670\u0653\u0640\u0654"
shapes, number = [], {}


def outline(glyph):
    if glyph not in number:
        number[glyph] = len(shapes)
        path = []
        pen = hb.DrawFuncs()
        pen.set_move_to_func(lambda x, y, d: d.append(f"M{x:.0f} {-y:.0f}"))
        pen.set_line_to_func(lambda x, y, d: d.append(f"L{x:.0f} {-y:.0f}"))
        pen.set_quadratic_to_func(lambda a, b, x, y, d: d.append(f"Q{a:.0f} {-b:.0f} {x:.0f} {-y:.0f}"))
        pen.set_cubic_to_func(lambda a, b, c, e, x, y, d: d.append(f"C{a:.0f} {-b:.0f} {c:.0f} {-e:.0f} {x:.0f} {-y:.0f}"))
        pen.set_close_path_func(lambda d: d.append("Z"))
        font.draw_glyph(glyph, pen, path)
        shapes.append("".join(path))
    return number[glyph]


def shape(text, stretch=(), colour={}):
    """(width, [[shape, x, y] or [shape, x, y, colour]]).

    stretch is [(first letter, end, feature, value)], colour is {place of a letter or mark in the text: 1 or 2}."""
    buf = hb.Buffer()
    buf.add_str(text)
    buf.direction, buf.script, buf.language = "rtl", "Arab", "ar"
    buf.cluster_level = hb.BufferClusterLevel.CHARACTERS
    features = {}
    if CROWDED in text:
        at = text.index(CROWDED) + 2
        stretch = tuple(stretch) + ((at, at + 1, "cv01", 3),)
    for a, b, name, value in stretch:
        features.setdefault(name, []).append((a, b, value))
    hb.shape(font, buf, features)
    x, out, tints = 0, [], []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        if info.codepoint == 0:
            raise SystemExit(f"no shape for a letter of {text!r}")
        if info.codepoint == CIRCLE:
            raise SystemExit(f"a mark without its letter in {text!r}")
        out.append((info.codepoint, x + pos.x_offset, -pos.y_offset))
        tints.append(colour.get(info.cluster, 0))
        x += pos.x_advance
    # A small alef, a madda and then a hamza over one join (Shubah 2:98): the font puts them on the letter before. The join is made
    # longer below, and here the marks are moved onto it. To be replaced when the font has its own rule for it.
    if CROWDED in text:
        names = [font.glyph_to_string(g) for g, _, _ in out]
        move = {"smallalef.joined": (-330, -90), "maddahabove": (-330, -330), "hamzaabove.joined": (-60, -75)}
        out = [(g, a + move.get(n, (0, 0))[0], b + move.get(n, (0, 0))[1]) for (g, a, b), n in zip(out, names)]
    # a fatha that lands on a shadda goes above it
    names = [font.glyph_to_string(g) for g, _, _ in out]
    for i, n in enumerate(names):
        for j, k in enumerate(names):
            if n == "fatha" and k == "shadda" and abs(out[i][1] - out[j][1]) < 150 and abs(out[i][2] - out[j][2]) < 100:
                out[i] = (out[i][0], out[i][1], out[j][2] - 190)
    return x, [[outline(g), a, b] + ([t] if t else []) for (g, a, b), t in zip(out, tints)]


def letters_of(word):
    """[(place, letter with its marks)]"""
    at = [i for i, c in enumerate(word) if not MARK.match(c)] + [len(word)]
    return [(a, word[a:b]) for a, b in zip(at, at[1:])]


def colours(word, other):
    """Colours for the letters that differ from the first riwayah, as in the mushafs of the PDFs: 2 (blue) for a letter merged into
    the next one, 1 (magenta) for any other difference."""
    a, b, out = letters_of(word), letters_of(other), {}
    for tag, _, _, i, j in difflib.SequenceMatcher(None, [x[1] for x in b], [x[1] for x in a], False).get_opcodes():
        if tag == "equal":
            continue
        same = "".join(x[1][0] for x in a) == "".join(x[1][0] for x in b)
        merged = same and j - i == 2 and b[i][1][1:] == "\u06e1" and a[i][1][1:] == "" and a[i + 1][1][1] == "\u0651"
        for at, text in a[i:j]:
            out.update({k: 2 if merged else 1 for k in range(at, at + len(text))})
    return out


def places(word):
    """Letters of a word that may be stretched: the last one, and a join inside the word."""
    letters = [i for i, c in enumerate(word) if not MARK.match(c)] + [len(word)]
    base = letters[:-1]
    # short words such as the preposition min keep their last letter short, as calligraphers do.
    # A tanween below the letter is stretched with it and would touch the line below, so those stay short too.
    end = [(base[-1], len(word), "cv01", LONG[word[base[-1]]])] if word[base[-1]] in LONG and len(base) > 3 and not set(word[base[-1]:]) & set("\u064d\u08f2") else []
    joins = [k for k in range(len(base) - 1) if word[base[k]] in JOINS and word[base[k + 1]] != "ء"]
    inside = [(base[k], letters[k + 1], "cv01", 4) for k in joins]
    return end, inside


texts = [json.load(open(pathlib.Path(folder) / f"{b}.json")) for b in books]
first = texts[0]
assert all(t["ayah_starts"] == first["ayah_starts"] and len(t["words"]) == len(first["words"]) for t in texts), "another count of ayat needs its own markers"
starts = first["ayah_starts"]
surah_of = {i for i in first["surah_starts"]}
ends = {}   # the word before which an ayah ends -> its number
count = 0
for k, i in enumerate(starts):
    if k:
        ends[i] = count
    count = 1 if i in surah_of else count + 1
signs = []
for t in texts:
    s = {}
    for i, k in t["marks"]:
        s.setdefault(i, []).append(t["mark_types"][k])
    signs.append(s)


def drawn(book, i):
    return texts[book]["words"][i] + "".join(m["sign"] for m in signs[book].get(i, []) if m["side"] == "after")


def ayah(i):
    return "\u06dd" + "".join(chr(0x660 + int(c)) for c in str(ends[i]))


def line(a, b, opens, closes):
    items = []
    if opens:
        items.append(([ayah(a)] * len(books), True))
    for i in range(a, b):
        if i > a and i in ends:
            items.append(([ayah(i)] * len(books), True))
        for m in signs[0].get(i, []):
            if m["side"] == "before":
                items.append(([m["sign"]] * len(books), True))
        items.append(([drawn(k, i) for k in range(len(books))], False))
    if closes:
        items.append(([ayah(b)] * len(books), True))
    use = [() for _ in items]
    width = lambda j: max(shape(w, use[j])[0] for w in set(items[j][0]))
    wide = [width(j) for j in range(len(items))]
    gap = lambda: (WIDTH - sum(wide)) / (len(items) - 1)
    before = gap()
    choices = [places(w[0]) if not fixed and len(set(w)) == 1 else ([], []) for w, fixed in items]
    # the last letters first, from the end of the line, then joins inside words; one step at a time, so that no word is pulled far
    for kind, wish, most_words, apart in ((0, WISH, 3, 1), (1, 0.32 * EM, 4, 1), (1, 0.45 * EM, 99, 0)):
        order = [j for j in reversed(range(len(items))) if choices[j][kind]]
        # not two long letters side by side
        order = [j for n, j in enumerate(order) if not n or order[n - 1] - j > apart][:most_words]
        for step in range(1, 6):
            for j in order:
                a1, b1, name, most = choices[j][kind][-1]
                if step > most or gap() <= wish:
                    continue
                old, was = use[j], wide[j]
                use[j] = tuple(u for u in old if u[0] != a1) + ((a1, b1, name, step),)
                wide[j] = width(j)
                if gap() < LEAST * 1.4:
                    use[j], wide[j] = old, was
    x, out, g = WIDTH, [], gap()
    for j, (words, _) in enumerate(items):
        x -= wide[j]
        got = []
        for w in words:
            size, glyphs = shape(w, use[j], colours(w, words[0]) if w != words[0] else {})
            got.append([[s, round(x + (wide[j] - size) / 2 + dx), dy, *tint] for s, dx, dy, *tint in glyphs])
        out.append(got[0] if all(q == got[0] for q in got) else {"each": got})
        x -= g
    return before / EM, g / EM, out


if __name__ == "__main__":
    pages = {}
    gaps = []
    for page, rows in json.load(open(pathlib.Path(__file__).with_name("own_lines.json"))).items():
        last = first["page_starts"][int(page)]
        pages[page] = []
        for k, row in enumerate(rows):
            a, opens = row if isinstance(row, list) else (row, False)
            nxt = rows[k + 1] if k + 1 < len(rows) else last
            b, moved = nxt if isinstance(nxt, list) else (nxt, False)
            w = line(a, b, opens, b in ends and not moved)
            gaps.append((round(w[0], 3), round(w[1], 3), page, k + 1))
            pages[page].append(w[2])
    json.dump({"em": EM, "width": WIDTH, "books": books, "shapes": shapes, "pages": pages}, open(output, "w"), separators=(",", ":"))
    print(len(gaps), "lines,", len(shapes), "shapes; space between words before", min(gaps)[0], "to", max(gaps)[0], "after", min(g[1] for g in gaps), "to", max(g[1] for g in gaps))
    print("tightest", sorted(gaps, key=lambda g: g[1])[:5], "loosest", sorted(gaps, key=lambda g: -g[1])[:5])
