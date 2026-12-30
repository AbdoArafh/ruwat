#!/usr/bin/env python3
"""Find where every ayah ends, in every mushaf, and which Hafs ayah it belongs to.

    python3 ayat.py MUSHAF_FILE HAFS_JSON BOUNDARIES_JSON OUTPUT

BOUNDARIES_JSON is data/book-boundary-primitives.json from https://github.com/quran-ws/qiraat-ayah-map

Output: the mushaf file it belongs to, the shape number of the opening bracket, and per book number:
  pages   how many ayat end on each of the 604 pages
  ends    only surahs that differ from Hafs: {surah: {Hafs ayah: [places inside it, does its own end count]}}
          A place inside is a number between 0 and 1. The same place has the same number in every book.
Every surah is checked: the count must fit, and the letters before each marker must match Hafs.
"""
import collections, hashlib, itertools, json, sys
from multiprocessing import Pool

from ayah_numbers import LIST
from reader import Mushaf

path, hafs, bounds, target = sys.argv[1:5]
AYAT = [s["ayah_count"] for s in json.load(open(hafs))["surahs"]]
POINTS = json.load(open(bounds))["surahs"]
SYSTEMS = {1: "madani-first", 2: "madani-last", 21: "madani-last", 3: "makki", 4: "makki", 5: "basri", 6: "basri",
           17: "basri", 18: "basri", 7: "dimashqi", 8: "dimashqi", 15: "madani-first", 16: "madani-first"}  # the rest: kufi


def read_page(job):
    """Per book: [(letters in reading order before each marker since the last one), ...]"""
    first, last, open_, close, digits = job
    m, out = Mushaf(path), []
    for number in range(first, last):
        row = {}
        for book, (_, _, box, letters) in m.page(number).items():
            count = collections.Counter(g[2] for g in letters)
            groups = []
            for y in sorted(count):
                if groups and y - groups[-1][-1] <= 260:
                    groups[-1].append(y)
                else:
                    groups.append([y])
            lines = [max(g, key=lambda y: count[y]) for g in groups if sum(count[y] for y in g) >= 6]
            events, seen = [], []
            for s, x, y, _ in letters:
                line = min(range(len(lines)), key=lambda i: abs(lines[i] - y))
                if s == open_:
                    if any(abs(x - a) < 100 and abs(y - b) < 100 for a, b in seen):
                        continue  # drawn twice to look bolder
                    seen.append((x, y))
                    # digits stand right of the opening bracket, before the closing one
                    end = min(g[1] for g in letters if g[0] == close and abs(g[2] - y) < 100 and g[1] > x)
                    inside = {g[1]: digits[g[0]] for g in letters if g[0] in digits and abs(g[2] - y) < 100 and x < g[1] < end}
                    shown, before = "", -99
                    for k in sorted(inside):  # some markers are drawn twice, a hair apart
                        if k - before > 25:
                            shown += str(inside[k])
                        before = k
                    events.append((line, -x, -int(shown)))
                elif s != close and s not in digits:
                    events.append((line, -x - 1, s))
            events.sort()
            parts, numbers = [[]], []
            for _, _, s in events:
                if s < 0:
                    numbers.append(-s)
                    parts.append([])
                else:
                    parts[-1].append(s)
            row[book] = parts, numbers
        out.append(row)
    return first, out


def options(surah, system):
    """The published ends, then the same with one disputed place changed."""
    points = POINTS.get(str(surah), {})
    base, places = {}, []
    for a, p in points.items():
        inner = p.get("internal", [])
        for i, q in enumerate(inner):
            places.append((int(a), round((i + 1) / (len(inner) + 1), 3)))
            base[places[-1]] = system in q["counted_by"]
        if "end" in p:
            places.append((int(a), 1))
            base[places[-1]] = system in p["end"]["counted_by"]
    for n in range(0, 3):
        for change in itertools.combinations(places, n):
            counted = {k: v != (k in change) for k, v in base.items()}
            ends = []
            for a in range(1, AYAT[surah - 1] + 1):
                ends += [(a, k) for (b, k), v in sorted(counted.items()) if b == a and k < 1 and v]
                if counted.get((a, 1), True):
                    ends.append((a, 1))
            yield n, change, ends


def alike(a, b):
    a, b = collections.Counter(a), collections.Counter(b)
    return sum((a & b).values()) / max(1, sum(a.values()))


def match(job):
    book, text, counts, hafs_text = job
    system, at, ends, notes, weak, seen = SYSTEMS.get(book, "kufi"), 0, {}, [], [], {}

    def score_of(i, key):
        if (i, key) not in seen:
            seen[i, key] = alike(text[i], hafs_text[key])
        return seen[i, key]

    for s in range(1, 115):
        best = None
        for changes, change, wanted in options(s, system):
            if best and changes > best[1]:
                break
            if len(wanted) != counts[s - 1]:
                continue
            scores = [score_of(at + i, (s, a)) for i, (a, k) in enumerate(wanted) if k == 1]
            score = sum(scores) / len(scores)
            if not best or score > best[0]:
                best = score, changes, change, wanted, scores
        assert best, ("no fit", book, s, at)
        score, _, change, wanted, scores = best
        assert score > .6, ("letters do not match", book, s, score)
        if change:
            notes.append(f"| surah {s} differs from the published {system} count at {change}, fits {score:.3f}")
        weak += [(round(v, 2), book, s, a) for v, (a, k) in zip(scores, [w for w in wanted if w[1] == 1]) if v < .6]
        at += len(wanted)
        by = {}
        for a, k in wanted:
            here = by.setdefault(a, [[], 0])
            if k < 1:
                here[0].append(k)
            else:
                here[1] = 1
        diff = {a: by.get(a, [[], 0]) for a in range(1, AYAT[s - 1] + 1) if by.get(a) != [[], 1]}
        if diff:
            ends[s] = diff
    assert at == len(text), (book, at, len(text))
    return book, ends, notes, weak


def main():
    m = Mushaf(path)
    # find the marker shapes by their place: brackets and digits are the shapes listed in ayah_numbers.json
    ids = {}
    for i, (units, _, ops) in enumerate(m.shapes):
        ids[hashlib.md5(repr((units // 2, tuple((c, *p) for c, p in ops))).encode()).hexdigest()] = i
    missing = [k for k in (LIST["open"], LIST["close"], *LIST["digits"]) if k not in ids]
    assert not missing, f"{len(missing)} marker shapes not found"
    marker = ids[LIST["open"]], ids[LIST["close"]], {ids[k]: v for k, v in LIST["digits"].items()}

    pages = [None] * 604
    with Pool() as pool:
        for first, rows in pool.imap_unordered(read_page, [(a, min(a + 38, 605), *marker) for a in range(1, 605, 38)]):
            pages[first - 1:first - 1 + len(rows)] = rows
    text, counts, over = {}, {}, []
    for book in m.books:
        flow, tail = [], []
        for number, row in enumerate(pages, 1):
            parts, numbers = row[book]
            for n in numbers:  # the printed numbers must run 1, 2, 3... in every surah
                if n == 1:
                    counts.setdefault(book, []).append(0)
                counts[book][-1] += 1
                assert counts[book][-1] == n, ("printed number", book, number, n)
            for part in parts[:-1]:
                tail = (tail + part)[-24:]
                flow.append(tail[-24:])
            tail += parts[-1]
            if parts[-1]:
                over.append((book, number, len(parts[-1])))
        text[book] = flow
        assert len(counts[book]) == 114
    hafs_text, at = {}, 0
    for s, n in enumerate(AYAT, 1):
        for a in range(1, n + 1):
            hafs_text[s, a] = text[10][at]
            at += 1
    assert at == len(text[10])
    result, weak = {}, []
    with Pool() as pool:
        jobs = [(b, text[b], counts[b], hafs_text) for b in m.books]
        for book, ends, notes, low in pool.imap(match, jobs):
            if book == 6:
                # In 8:42 and 8:44 the words before the extra marker are the same, and the published count has it in
                # the first. This mushaf prints it in the second. The map follows what is printed.
                k = next(k for k in ends if int(k) == 8)
                ends[k] = {{42: 44}.get(int(a), int(a)): v for a, v in ends[k].items()}
            result[book] = {"pages": [len(r[book][1]) for r in pages], "ends": ends}
            weak += low
            print(book, len(text[book]), "ayat", *notes, flush=True)
    print("ayat that continue on the next page (book, page, letters left):", over)
    print("weak letter matches:", sorted(weak)[:20])
    mushaf = hashlib.sha256(open(path, "rb").read()).hexdigest()[:10]
    json.dump({"mushaf": mushaf, "marker": marker[0], "books": result}, open(target, "w"), separators=(",", ":"))


if __name__ == "__main__":
    main()
