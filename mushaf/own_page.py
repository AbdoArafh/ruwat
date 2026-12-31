#!/usr/bin/env python3
"""Trial of our own mushaf (stage 8): pages where every word has one fixed place for all riwayat.

    pip install uharfbuzz
    python3 own_page.py FONT TEXT_FOLDER OUTPUT.json hafs shubah [--places PLACES.json]

FONT is oldmadina.ttf of github.com/DigitalKhatt/oldmadinafont (SIL Open Font License 1.1). TEXT_FOLDER holds one published text for each
riwayah ({book}.json). Words are only drawn, never changed. own_lines.json says which word begins each line.
PLACES holds the room that a calligrapher gave each word and each joined part of it, measured on a page: our letters are fitted to it.
Without it the lines are filled by rule.
"""
import difflib, json, pathlib, re, sys
import uharfbuzz as hb

PLACES = json.load(open(sys.argv[sys.argv.index("--places") + 1])) if "--places" in sys.argv else None
font_file, folder, output, *books = sys.argv[1:sys.argv.index("--places") if PLACES else None]
font = hb.Font(hb.Face(hb.Blob.from_file_path(font_file)))
EM = font.face.upem
CIRCLE = font.get_nominal_glyph(0x25CC)   # drawn under a mark that finds no letter
WIDTH = (17.3 if PLACES else 15.6) * EM   # a line, in sizes of the letters
KAF_FROM = 0.42 * EM   # a line this loose gets a wide kaf
CLEAR = 0.05 * EM   # the least distance between the ink of two words
WISH = 0.095 * EM   # the space between two words: letters are made longer while it is more than this
# Which letters may be longer follows the rules of the font itself (table justdfa in its features.fea): a join grows on both its letters.
LAST = {**dict.fromkeys("بتثكن", 4), **dict.fromkeys("ىصضسشفقيئ", 2)}   # last letters with a long form, and how long
NEXT = "ئبتثنيجحخسشصضطظعغفقكلمهـ"   # letters that join the one after them
RIGHT = "بتثنيئجحخسشصضطظعغفقمه"   # letters whose join may grow
KAF_LESS, KAF_MORE, KAF_STEP = int(0.24 * EM), int(0.5 * EM), int(0.02 * EM)   # how much narrower and wider the body of the wide kaf may be
MARK = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06dc\u06df-\u06e8\u06ea-\u06ed\u08c9-\u08ff]")
WIDE = re.compile(r"kaf\.(init|medi)(\.beforelam)?\.ii")
SUKUN = "headkhah"   # its name in the font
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


BAND = EM // 40
sides = {}


def side(number_of_shape):
    """{height: (leftmost, rightmost ink)} of a shape, in bands"""
    if number_of_shape not in sides:
        out, last = {}, (0, 0)
        for op, numbers in re.findall("([MLQC])([^MLQCZ]*)", shapes[number_of_shape]):
            v = [float(n) for n in numbers.split()]
            end = (v[-2], v[-1])
            if op != "M":
                steps = 24
                for k in range(steps + 1):
                    t = k / steps
                    if op == "Q":
                        x, y = ((1 - t) ** 2 * last[q] + 2 * t * (1 - t) * v[q] + t * t * v[2 + q] for q in (0, 1))
                    elif op == "C":
                        x, y = ((1 - t) ** 3 * last[q] + 3 * t * (1 - t) ** 2 * v[q] + 3 * t * t * (1 - t) * v[2 + q] + t ** 3 * v[4 + q] for q in (0, 1))
                    else:
                        x, y = (last[q] + t * (end[q] - last[q]) for q in (0, 1))
                    b = round(y / BAND)
                    lo, hi = out.get(b, (x, x))
                    out[b] = (min(lo, x), max(hi, x))
            last = end
        sides[number_of_shape] = out
    return sides[number_of_shape]


def edge(glyphs, left):
    """{band: leftmost or rightmost ink} of a word"""
    out = {}
    for s, x, y, *_ in glyphs:
        for b, ends in side(s).items():
            b += round(y / BAND)
            v = ends[0 if left else 1] + x
            out[b] = v if b not in out else (min if left else max)(out[b], v)
    return out


def wide_kaf(glyph, more):
    """The wide kaf with a body that is `more` wider or narrower. Its head stays as it is and only the long strokes under it grow, as
    in the font's own source (kaf.init.ii, third parameter), whose finished files hold one width only."""
    key = (glyph, more)
    if key not in number:
        path = shapes[outline(glyph)]
        a, b = 0.55 * EM, 1.10 * EM

        def move(m):
            v = [float(n) for n in m.group(2).split()]
            for q in range(0, len(v), 2):
                v[q] += more * min(1, max(0, (v[q] - a) / (b - a)))
            return m.group(1) + " ".join(f"{n:.0f}" for n in v)

        number[key] = len(shapes)
        shapes.append(re.sub("([MLQC])([^MLQCZ]*)", move, path))
    return number[key]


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
    body = {a: value for a, _, name, value in stretch if name == "body"}
    for a, b, name, value in stretch:
        if name != "body":
            features.setdefault(name, []).append((a, b, value))
    hb.shape(font, buf, features)
    wider = {}
    x, out, tints = 0, [], []
    shape.places = [(i.cluster, p.x_advance > 60) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        if info.codepoint == 0:
            raise SystemExit(f"no shape for a letter of {text!r}")
        if info.codepoint == CIRCLE:
            raise SystemExit(f"a mark without its letter in {text!r}")
        out.append((info.codepoint, x + pos.x_offset, -pos.y_offset))
        tints.append(colour.get(info.cluster, 0))
        if info.cluster in body and WIDE.match(font.glyph_to_string(info.codepoint)):
            wider[len(out) - 1] = body[info.cluster]
            x += body[info.cluster]
        x += pos.x_advance
    # A small alef, a madda and then a hamza over one join (Shubah 2:98): the font puts them on the letter before. The join is made
    # longer below, and here the marks are moved onto it. To be replaced when the font has its own rule for it.
    if CROWDED in text:
        names = [font.glyph_to_string(g) for g, _, _ in out]
        move = {"smallalef.joined": (-330, -90), "maddahabove": (-330, -330), "hamzaabove.joined": (-60, -75)}
        out = [(g, a + move.get(n, (0, 0))[0], b + move.get(n, (0, 0))[1]) for (g, a, b), n in zip(out, names)]
    names = [font.glyph_to_string(g) for g, _, _ in out]
    # a sukun that lands on the stem of a tah goes above it
    for i, n in enumerate(names):
        for j, k in enumerate(names):
            if SUKUN in n and k.startswith("tah."):
                a, b = (edge([[outline(out[q][0]), out[q][1], out[q][2]]], False) for q in (i, j))
                c, e = (edge([[outline(out[q][0]), out[q][1], out[q][2]]], True) for q in (i, j))
                if any(c[h] < b[h] and e[h] < a[h] for h in a if h in b):
                    out[i] = (out[i][0], out[i][1], out[i][2] - (max(a) - min(b) + 2) * BAND)
    # a fatha that lands on a shadda goes above it
    for i, n in enumerate(names):
        for j, k in enumerate(names):
            if n == "fatha" and k == "shadda" and abs(out[i][1] - out[j][1]) < 150 and abs(out[i][2] - out[j][2]) < 100:
                out[i] = (out[i][0], out[i][1], out[j][2] - 190)
    return x, [[wide_kaf(g, wider[i]) if wider.get(i) else outline(g), a, b] + ([t] if t else []) for i, ((g, a, b), t) in enumerate(zip(out, tints))]


def names_of(text, stretch):
    """{place of a letter: name of its shape}"""
    buf = hb.Buffer()
    buf.add_str(text)
    buf.direction, buf.script, buf.language = "rtl", "Arab", "ar"
    buf.cluster_level = hb.BufferClusterLevel.CHARACTERS
    features = {}
    for a, b, name, value in stretch:
        features.setdefault(name, []).append((a, b, value))
    features.pop("body", None)
    hb.shape(font, buf, features)
    out = {}
    for i in buf.glyph_infos:
        if not MARK.match(text[i.cluster]):
            out[i.cluster] = out.get(i.cluster, "") + font.glyph_to_string(i.codepoint)
    return out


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


def growth(word, fit=False):
    """The ways to make a word longer, best first: [(kind, most steps, step -> stretch)]."""
    ls = letters_of(word)
    c = [t[0] for _, t in ls]
    at = [a for a, _ in ls]
    marks = [(a + 1, a + len(t)) for a, t in ls]
    out = []
    fatha = lambda k, v: [(marks[k][0], marks[k][1], "cv01", v)] if marks[k][0] < marks[k][1] else []
    for k in range(len(c) - 1):   # the wide kaf
        if c[k] == "ك":
            make = lambda v, k=k: [(at[k], at[k] + 1, "cv03", 1), (at[k + 1], at[k + 1] + 1, "cv03", 1),
                                   (at[k], at[k] + 1, "body", (v - 1) * KAF_STEP - KAF_LESS)] + fatha(k, 1)
            if WIDE.match(names_of(word, make(1)).get(at[k], "")):
                out.append(("kaf", (KAF_LESS + KAF_MORE) // KAF_STEP + 1, make))
    # short words such as the preposition min keep their last letter short, as calligraphers do. A tanween below the letter is
    # stretched with it and would touch the line below, so those stay short too.
    if c[-1] in LAST and (len(c) > 3 or fit) and not set(ls[-1][1]) & set("\u064d\u08f2"):
        out.append(("last", LAST[c[-1]] * (2 if fit else 1), lambda v: [(at[-1], at[-1] + 1, "cv01", v)] + fatha(len(c) - 1, 1 + v // 3)))
    joins = []
    for k in range(len(c) - 1):
        a, b, end = c[k], c[k + 1], k + 2 == len(c) or c[k + 1] not in NEXT
        if a not in RIGHT or (b == "ق" and end) or (a in "ئبتثني" and b in "رز" and k and c[k - 1] in NEXT) or b in "كـء" or a == "ـ":
            continue
        tall = end and b in "آادذٱأإلهة"
        rank = 0 if a in "بتثنيسشصض" and b in "بتثنيم" else 1 if tall else 2 if b in "رز" else 3
        make = lambda v, k=k, tall=tall: [(at[k], at[k] + 1, "cv01", v), (at[k + 1], at[k + 1] + 1, "cv02", v if tall else 2 * v)]
        # some joined forms can't grow; stretching only one side of a join would leave a step in it
        x, y = names_of(word, ()), names_of(word, make(1))
        if x.get(at[k]) != y.get(at[k]) and x.get(at[k + 1]) != y.get(at[k + 1]):
            joins.append((rank, -k, make))
    for n, (_, _, make) in enumerate(sorted(joins, key=lambda j: j[:2])):
        out.append((f"join{min(n, 1)}", (8 if fit else 3) if len(c) > 2 or fit else 1, make))
    return out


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
    ways = [growth(w[0]) if not fixed and len(set(w)) == 1 else [] for w, fixed in items]
    level = {}   # (word, way) -> steps taken

    def take(j, n, step):
        """Make one way of a word longer if the line still has room for it."""
        old = level.get((j, n), 0)
        kind, most, make = ways[j][n]
        if step > most or old >= step:
            return False
        was, size = use[j], wide[j]
        level[j, n] = step
        use[j] = tuple(u for q in range(len(ways[j])) if level.get((j, q)) for u in ways[j][q][2](level[j, q]))
        wide[j] = width(j)
        if gap() < WISH or wide[j] <= size:
            level[j, n], use[j], wide[j] = old, was, size
            return False
        return True

    find = lambda kind: [(j, n) for j in range(len(items)) for n, w in enumerate(ways[j]) if w[0] == kind]
    # 1. one or two long last letters: first the words before an ayah number, then from the end of the line
    done = []
    for j, n in sorted(find("last"), key=lambda q: (not (q[0] + 1 < len(items) and items[q[0] + 1][1]), -q[0])):
        if len(done) < (1 if before < 0.35 * EM else 2) and all(abs(j - q) > 1 for q in done):
            for step in range(1, ways[j][n][1] + 1):
                if take(j, n, step) and j not in done:
                    done.append(j)
    # 2. one wide kaf, only in a loose line. The favourite mushaf widens 30 of the 131 on these pages: the nearest to the end of the
    # line is taken here. It starts narrow, and takes what is left at the end.
    wide_one = None
    if before > KAF_FROM:
        for j, n in reversed(find("kaf")):
            if take(j, n, 1):
                wide_one = (j, n)
                break
    # 3. small steps shared by the whole line: every join a little before any join a lot
    for step in (1, 2, 3):
        for kind in ("join0", "join1", "last"):
            for j, n in reversed(find(kind)):
                take(j, n, step)
        if wide_one:   # each kaf gets the width that its own line needs
            for v in range(2, min(ways[wide_one[0]][wide_one[1]][1], 13 * step) + 1):
                take(*wide_one, v)
    # words whose ink would touch get more room, taken from the other spaces of the line
    ink = [[shape(w, use[j]) for w in sorted(set(items[j][0]))] for j in range(len(items))]

    def free(j):
        """How near the ink of word j+1 comes to word j when there is no space between them."""
        least = 9 * EM
        for size, right in ink[j]:
            a = edge([[s, dx + (wide[j] - size) / 2, dy] for s, dx, dy in right], True)
            for size2, left in ink[j + 1]:
                b = edge([[s, dx + (wide[j + 1] - size2) / 2 - wide[j + 1], dy] for s, dx, dy in left], False)
                least = min([least] + [a[k] - b[q] for k in a for q in (k - 1, k, k + 1) if q in b])
        return least

    need = [CLEAR - free(j) for j in range(len(items) - 1)]
    room, spaces = WIDTH - sum(wide), [gap()] * (len(items) - 1)
    for _ in range(20):   # raise the spaces that are too small, share the rest
        fixed = [n for n, g in zip(need, spaces) if n >= g - 0.01]
        rest = len(spaces) - len(fixed)
        if not rest:
            break
        share = (room - sum(fixed)) / rest
        spaces = [n if n >= g - 0.01 else share for n, g in zip(need, spaces)]
    x, out, g = WIDTH, [], gap()
    for j, (words, _) in enumerate(items):
        x -= wide[j]
        got = []
        for w in words:
            size, glyphs = shape(w, use[j], colours(w, words[0]) if w != words[0] else {})
            got.append([[s, round(x + (wide[j] - size) / 2 + dx), dy, *tint] for s, dx, dy, *tint in glyphs])
        out.append(got[0] if all(q == got[0] for q in got) else {"each": got})
        x -= spaces[j] if j < len(spaces) else 0
    return before / EM, g / EM, out


NOT_JOINING = set("اأإآٱدذرزوؤةىء")


def parts(word, stretch=(), colour={}):
    """The joined parts of a word: [[right, left, glyphs]], x counted from the right end of the word. The ends are those of the
    letters, without the marks."""
    of, k = {}, 0
    for at, t in letters_of(word):
        of[at] = k
        k += t[0] in NOT_JOINING
    size, glyphs = shape(word, stretch, colour)
    out, last = {}, 0
    for (cluster, is_letter), g in zip(shape.places, glyphs):
        k = of[max(a for a in of if a <= cluster)]
        q = out.setdefault(k, [-9e9, 9e9, []])
        q[2].append([g[0], g[1] - size, *g[2:]])
        if is_letter and side(g[0]):
            ink = [v for e in side(g[0]).values() for v in e]
            q[0], q[1] = max(q[0], max(ink) + g[1] - size), min(q[1], min(ink) + g[1] - size)
    return [out[k] for k in sorted(out)]


fitted = {}


def fit(word, room, wide):
    """The stretch that brings each joined part of a word nearest to the room it was given. room is a list of widths, one for each
    part, or one width for the whole word, which is the last of the list. wide: the calligrapher drew a wide kaf in this word."""
    key = (word, tuple(room), wide)
    if key in fitted:
        return fitted[key]
    ways = growth(word, True)
    make = lambda level: tuple(u for n, v in enumerate(level) if v for u in ways[n][2](v))

    def cost(level):
        p = parts(word, make(level))
        off = ((max(q[0] for q in p) - min(q[1] for q in p) - room[-1]) / EM) ** 2
        if len(room) == len(p) + 1:
            off += 0.5 * sum(((q[0] - q[1] - r) / EM) ** 2 for q, r in zip(p, room))
        # many small steps rather than one long pull
        return off + sum({"last": 0.0001, "kaf": 0}.get(ways[n][0], 0.0008) * v * v for n, v in enumerate(level))

    best = None
    kafs = [n for n, w in enumerate(ways) if w[0] == "kaf"]
    for begin in kafs if wide and kafs else [None]:
        level = [0] * len(ways)
        if begin is not None:
            level[begin] = 12
        now, step = cost(level), True
        while step:
            step = None
            for n, w in enumerate(ways):
                if w[0] == "kaf" and n != begin:
                    continue
                for d in ((1, -1, 5, -5) if w[0] == "kaf" else (1, -1)):
                    v = level[n] + d
                    if (1 if w[0] == "kaf" else 0) <= v <= w[1]:
                        c = cost(level[:n] + [v] + level[n + 1:])
                        if c < now - 1e-6 and (step is None or c < step[0]):
                            step = (c, n, v)
            if step:
                now = step[0]
                level[step[1]] = step[2]
        if best is None or now < best[0]:
            best = (now, make(level))
    fitted[key] = best[1]
    return best[1]


def least(a, b):
    """The smallest distance between the ink of glyphs a and the ink of glyphs b to their left"""
    a, b = edge(a, True), edge(b, False)
    return min([9 * EM] + [a[k] - b[q] for k in a for q in (k - 1, k, k + 1) if q in b])


def placed_line(a, b, opens, closes, places):
    items = [ayah(a)] if opens else []
    items = [([w] * len(books), True) for w in items]
    for i in range(a, b):
        if i > a and i in ends:
            items.append(([ayah(i)] * len(books), True))
        items += [([m["sign"]] * len(books), True) for m in signs[0].get(i, []) if m["side"] == "before"]
        items.append(([drawn(k, i) for k in range(len(books))], False))
    if closes:
        items.append(([ayah(b)] * len(books), True))
    assert len(items) == len(places)
    at = lambda v: WIDTH * (1 - v / 1000)
    drawings, off = [], []
    for here, ((words, fixed), (right, left, rooms, _, wide)) in enumerate(zip(items, places)):
        right, left = at(right), at(left)
        mine = {}
        for w in sorted(set(words)):
            if fixed:
                size, g = shape(w)
                mine[w] = [[[s, x - size + (right + left + size) / 2, y] for s, x, y in g]]
                continue
            n = len(parts(w))
            use = fit(w, ([at(u) - at(v) for u, v in rooms] if len(rooms) == n else []) + [right - left], wide)
            p = parts(w, use, colours(w, words[0]) if w != words[0] else {})
            whole = max(q[0] for q in p), min(q[1] for q in p)
            off.append((whole[0] - whole[1] - right + left) / EM)
            # what is left goes between the joined parts, a little to each, and the word stands in the middle of its room
            more = min(0.05 * EM, max(-0.03 * EM, (right - left - whole[0] + whole[1]) / (n - 1))) if n > 1 else 0
            spare = (right - left - whole[0] + whole[1] - more * (n - 1)) / 2
            shift = -spare if here == 0 else spare if here == len(items) - 1 else 0   # the ends of a line stay at its edges
            move = [(right + left - whole[0] - whole[1]) / 2 - shift + more * ((n - 1) / 2 - k) for k in range(n)]
            mine[w] = [[[s, x + m, *y] for s, x, *y in q[2]] for q, m in zip(p, move)]
        drawings.append({w: [g for q in v for g in q] for w, v in mine.items()})
    move = [0] * len(items)
    near = [min(least(x, y) for x in p.values() for y in q.values()) for p, q in zip(drawings, drawings[1:])]
    for _ in range(40):
        for k, n in enumerate(near):
            short = CLEAR - n - move[k] + move[k + 1]
            if short > 0:
                move[k] += short / 2
                move[k + 1] -= short / 2
    out = []
    for (words, _), d, m in zip(items, drawings, move):
        got = [[[s, round(x + m), *y] for s, x, *y in d[w]] for w in words]
        out.append(got[0] if all(q == got[0] for q in got) else {"each": got})
    return max(abs(m) for m in move) / EM, off, out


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
            if PLACES:
                w = placed_line(a, b, opens, b in ends and not moved, PLACES[page][k])
                gaps.append((round(w[0], 3), w[1], page, k + 1))
                pages[page].append(w[2])
                continue
            w = line(a, b, opens, b in ends and not moved)
            gaps.append((round(w[0], 3), round(w[1], 3), page, k + 1))
            pages[page].append(w[2])
    json.dump({"em": EM, "width": WIDTH, "books": books, "shapes": shapes, "pages": pages}, open(output, "w"), separators=(",", ":"))
    if PLACES:
        off = sorted(abs(v) for g in gaps for v in g[1])
        print(len(gaps), "lines,", len(shapes), "shapes; width of a word against the room it was given, in sizes of the letters: half within", round(off[len(off) // 2], 3), "nine of ten within", round(off[len(off) * 9 // 10], 3), "worst", round(off[-1], 2))
        print("words moved apart by at most", max(g[0] for g in gaps), [g[2:] for g in gaps if g[0] > 0.15])
        sys.exit()
    print(len(gaps), "lines,", len(shapes), "shapes; space between words before", min(gaps)[0], "to", max(gaps)[0], "after", min(g[1] for g in gaps), "to", max(g[1] for g in gaps))
    print("tightest", sorted(gaps, key=lambda g: g[1])[:5], "loosest", sorted(gaps, key=lambda g: -g[1])[:5])
