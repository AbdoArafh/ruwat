"""Puts back marks that the PDFs print away from their word, removes stray dots, and corrects a misprinted vowel and a misplaced
ayah marker. Only what is listed in marks.json, each approved by the project owner. Every shape comes from the mushafs themselves. Anything that is not exactly as listed stops the conversion.
"""
import difflib, json, pathlib

from ayah_numbers import markers

LIST = json.loads((pathlib.Path(__file__).parent / "marks.json").read_text(encoding="utf-8"))


def lines(glyphs):
    """The height of each line. Rounding can move a letter by one."""
    out = []
    for y in sorted({g[2] for g in glyphs}):
        if not out or y - out[-1] > 9:
            out.append(y)
    return out


def ayah_end(w, books):
    """Moves an ayah marker. The words after it move along, to the places they have in a mushaf with the marker in the right place."""
    page, model = (books[b][w["page"] - 1][2] for b in (w["book"], w["model"]))
    ours, theirs = lines(page), lines(model)
    assert len(ours) == len(theirs), ("not as listed", w)
    first, last = (n - 1 for n in w["lines"])
    line = lambda g, ys: min(range(len(ys)), key=lambda i: abs(ys[i] - g[2]))
    part = [i for i, g in enumerate(page) if first <= line(g, ours) <= last]
    a = [page[i] for i in part]
    b = [g for g in model if first <= line(g, theirs) <= last]
    assert part == list(range(part[0], part[-1] + 1)), ("not as listed", w)
    marks_a, marks_b = list(markers(a)), list(markers(b))
    assert [m[2] for m in marks_a] == [m[2] for m in marks_b] == w["numbers"], ("not as listed", w)
    in_marker = lambda i, ms: any(m[0] <= i <= m[1] for m in ms)
    ia = [i for i in range(len(a)) if not in_marker(i, marks_a)]
    ib = [i for i in range(len(b)) if not in_marker(i, marks_b)]
    size, y = a[0][3], lambda g: ours[line(g, theirs)]
    out, odd = {}, []
    for kind, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [a[i][0] for i in ia], [b[i][0] for i in ib], autojunk=False).get_opcodes():
        if kind == "equal":
            for i, j in zip(ia[i1:i2], ib[j1:j2]):
                out[j] = (a[i][0], b[j][1], y(b[j]), *a[i][3:])
        else:
            odd.append((i2 - i1, j2 - j1))
            if i2 > i1:  # a mark of its own: it keeps its distance from the letter after it
                i, j = ia[i1], ib[j1]
                out[j] = (a[i][0], b[ib[j2]][1] + a[i][1] - a[ia[i2]][1], y(b[j]), *a[i][3:])
    assert sorted(odd) == [(0, 1), (1, 1)] and len(out) == len(ia), ("not as listed", w, odd)  # the joining of two words in 8:44
    for m in marks_b:
        for j in range(m[0], m[1] + 1):
            out[j] = (b[j][0], b[j][1], y(b[j]), size, *b[j][4:])
    page[part[0]:part[-1] + 1] = [out[j] for j in sorted(out)]


def fix(books):
    for w in LIST["move"]:
        glyphs = books[w["book"]][w["page"] - 1][2]
        at = lambda shape, place: [i for i, g in enumerate(glyphs) if g[0] == bytes.fromhex(shape) and list(g[1:3]) == place]
        mark, letter = at(w["shape"], w["from"]), at(w["before"], w["to"])
        assert len(mark) == len(letter) == 1 and glyphs[mark[0]][3] == glyphs[letter[0]][3], ("not as listed", w, mark, letter)
        g, next_ = glyphs[mark[0]], glyphs[letter[0]]
        glyphs.remove(g)
        glyphs.insert(glyphs.index(next_), (g[0], *w["to"], *g[3:]))
    for w in LIST["remove"]:
        glyphs = books[w["book"]][w["page"] - 1][2]
        dot = [g for g in glyphs if g[0] == bytes.fromhex(w["shape"]) and list(g[1:3]) == w["at"]]
        assert len(dot) == 1, ("not as listed", w, dot)
        glyphs.remove(dot[0])
    for w in LIST["replace"]:
        glyphs = books[w["book"]][w["page"] - 1][2]
        at = [i for i, g in enumerate(glyphs) if g[0] == bytes.fromhex(w["shape"]) and list(g[1:3]) == w["at"]]
        # some mushafs print a mark twice at the same place, to look bolder
        assert at and at == list(range(at[0], at[-1] + 1)) and len({glyphs[i] for i in at}) == 1, ("not as listed", w, at)
        assert glyphs[at[-1] + 1][0] == bytes.fromhex(w["letter"]), ("not as listed", w, at)
        for i in at:
            glyphs[i] = (bytes.fromhex(w["with"]), *glyphs[i][1:])
    for w in LIST["ayah_end"]:
        ayah_end(w, books)
    print(len(LIST["replace"]), "vowels corrected,", len(LIST["ayah_end"]), "ayah end moved")
    print(len(LIST["move"]), "marks put back,", len(LIST["remove"]), "stray dots removed")
