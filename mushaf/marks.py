"""Puts back marks that the PDFs print away from their word or leave out, removes stray dots, and corrects misprinted vowels, misplaced
ayah markers and a missing word. Only what is listed in marks.json and letters.json, each approved by the project owner. Every shape comes from the mushafs themselves. Anything that is not exactly as listed stops the conversion.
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


def on_line(glyphs, y):
    return [i for i, g in enumerate(glyphs) if abs(g[2] - y) < 10]


def places(w, books):
    """Gives a line the places it has in another mushaf with the same letters. Only the order on the paper changes."""
    page, model = (books[b][w["page"] - 1][2] for b in (w["book"], w["model"]))
    ours = on_line(page, w["y"])
    height = lines(model)[min(range(len(lines(page))), key=lambda i: abs(lines(page)[i] - w["y"]))]
    theirs = [model[i] for i in on_line(model, height)]
    line = [page[i] for i in ours]
    found = [m for m in markers(line)]
    assert w["ayah"] in [m[2] for m in found] and len(line) == len(theirs) and abs(line[0][3] - theirs[0][3]) <= 3, ("not as listed", w)
    assert all(abs(f(g[1] for g in line) - f(g[1] for g in theirs)) <= 40 for f in (min, max)), ("other margins", w)
    first = {i: m[0] for m in found for i in range(m[0], m[1] + 1)}  # a number keeps its own digits and their distances
    assert all(a[0] == b[0] or i in first for i, (a, b) in enumerate(zip(line, theirs))), ("not as listed", w)
    for k, i in enumerate(ours):
        g, x = page[i], theirs[k][1]
        if k in first:
            x = theirs[first[k]][1] + g[1] - line[first[k]][1]
        page[i] = (g[0], x, *g[2:])


def swap(w, books):
    """An ayah number at the end of a line changes places with the word before it."""
    page = books[w["book"]][w["page"] - 1][2]
    line = on_line(page, w["y"])
    number = [i for i in line if w["marker"] <= page[i][1] < w["word"]]
    word = [i for i in line if w["word"] <= page[i][1] < w["next"]]
    found = [m for m in markers([page[i] for i in number])]
    assert len(found) == 1 and found[0][2] == w["ayah"] and found[0][:2] == (0, len(number) - 1), ("not as listed", w)
    assert min(page[i][1] for i in number) == w["marker"] and min(page[i][1] for i in word) == w["word"], ("not as listed", w)
    for part, move in (number, w["next"] - w["word"]), (word, w["marker"] - w["word"]):
        for i in part:
            page[i] = (page[i][0], page[i][1] + move, *page[i][2:])


def words(w, books):
    """Puts whole words, copied with their colours from the same mushaf, in the place of damaged ones."""
    page, source = (books[w["book"]][p - 1][2] for p in (w["page"], w["from"]["page"]))
    out = [i for i in on_line(page, w["y"]) if w["out"][0] <= page[i][1] < w["out"][1]]
    assert len(out) == w["count"] and out == list(range(out[0], out[-1] + 1)), ("not as listed", w, len(out))
    size, new = page[out[0]][3], []
    for (y, left, right, count), to in zip(w["from"]["words"], w["to"]):
        word = [source[i] for i in on_line(source, y) if left <= source[i][1] < right]
        assert len(word) == count, ("not as listed", w, len(word))
        start = min(g[1] for g in word)
        new += [(g[0], to + round((g[1] - start) * size / g[3]), page[out[0]][2], size, *g[4:]) for g in word]
    page[out[0]:out[-1] + 1] = new


def room(page, y, w):
    """Makes space for a letter that joins its neighbours, or closes the space of one taken out: what follows moves, and every space of the line gives an equal share."""
    for i, g in enumerate(page):
        if g[2] == y:
            share = round(sum(g[1] <= x for x in w["spaces"]) * w["width"] / len(w["spaces"]))
            page[i] = (g[0], g[1] + share - (w["width"] if g[1] < w["after"] else 0), *g[2:])


def letters(books):
    """The corrections of letters.json: shapes taken out of a line and shapes put in it, by their numbers in numbers.json."""
    folder = pathlib.Path(__file__).parent
    name = [bytes.fromhex(k) for k, _ in json.loads((folder / "numbers.json").read_text())["shapes"]]
    done = json.loads((folder / "letters.json").read_text(encoding="utf-8"))
    for w in done:
        page = books[w["book"]][w["page"] - 1][2]
        found = lambda x, shape=None: [i for i, g in enumerate(page) if g[1] == x and g[2] == w["y"] and shape in (None, g[0])]
        line = lambda x: min((abs(g[1] - x), i) for i, g in enumerate(page) if g[2] == w["y"])[1]
        at = []
        for n, x in w["out"]:
            i = found(x, name[n])
            assert i, ("not as listed", w)
            at.append(i[0])
            del page[i[0]]
        # some marks are printed twice in the same place, to look bolder: each copy has its own entry
        assert not any(found(x, name[n]) for n, x in w["out"]), ("a copy is left", w)
        if "room" in w:
            room(page, w["y"], w["room"])
        new = [(name[n], x, w["y"], page[line(x)][3], tuple(bytes.fromhex(c[0][1:])) if c else (0, 0, 0), 0) for n, x, *c in w["put"]]
        if new:
            # a mark is written just before its letter
            first = min(at) if at else line(w["put"][0][1])
            page[first:first] = new
        if "bottom" in w:  # the page was cut above the missing mark
            size, box, page = books[w["book"]][w["page"] - 1]
            books[w["book"]][w["page"] - 1] = (size, (*box[:3], w["bottom"]), page)
    print(len(done), "words corrected")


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
    for w in LIST["add"]:
        glyphs = books[w["book"]][w["page"] - 1][2]
        letter = [i for i, g in enumerate(glyphs) if g[0] == bytes.fromhex(w["letter"]) and list(g[1:3]) == w["at"]]
        used = any(g[0] == bytes.fromhex(w["shape"]) for p in books[w["book"]] for g in p[2])
        before = glyphs[letter[0] - 1] if letter else None  # a mark is written just before its letter, at the same place
        assert len(letter) == 1 and used and abs(before[1] - w["at"][0]) > 50, ("not as listed", w, letter)
        glyphs.insert(letter[0], (bytes.fromhex(w["shape"]), *glyphs[letter[0]][1:]))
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
    for w in LIST["places"]:
        places(w, books)
    for w in LIST["swap"]:
        swap(w, books)
    for w in LIST["words"]:
        words(w, books)
    letters(books)
    print(len(LIST["places"]) + len(LIST["swap"]), "ayah numbers moved back one word,", len(LIST["words"]), "words copied in")
    print(len(LIST["replace"]), "vowels corrected,", len(LIST["ayah_end"]), "ayah end moved")
    print(len(LIST["move"]), "marks put back,", len(LIST["remove"]), "stray marks removed,", len(LIST["add"]), "marks added")
