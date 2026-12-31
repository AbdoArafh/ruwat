#!/usr/bin/env python3
"""Match every word of every mushaf with its word in Hafs, and find which riwayat draw it alike.

    node words_dump.js WEB_BUILD WORDS_FOLDER
    python3 words.py WORDS_FOLDER quran.db OUTPUT

Words are matched by their letter shapes, in order, inside ayat that begin and end at the same place. A word with
no match is left out. Nothing is typed: the app cuts the word from the mushaf itself.
quran.db (Tafsir Center) says how many words each ayah has and how Hafs spells them. The spelling is only used to
learn which letters are the same letter drawn wider or joined in another way.

Output:
  books   the order of the mushafs in the patterns
  count   words in each Hafs ayah
  other   {book: {Hafs ayah: [places, ...]}} for groups of ayat whose words do not pair one to one: per Hafs word, its places
          among the words of the group in that mushaf (none, one, or more when the drawing is split)
  kinds   patterns: per mushaf a letter, the same letter for the same drawing, "." for no match
  word    per Hafs word, its pattern
"""
import collections, difflib, itertools, json, pathlib, re, sqlite3, sys
from multiprocessing import Pool

folder, database, target = sys.argv[1:4]
BOOKS = [1, 2, 21, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
PAUSE = {82, 87, 167, 389, 475, 490, 514, 527, 556, 589, 737, 829}
# Hafs words the mushaf draws together (bada ma, duna dhalika) or in two pieces: words of the ayah -> drawn pieces
HAND = {(2, 181): {2: [2], 3: [2]}, (7, 168): {7: [7], 8: [7]}, (13, 37): {7: [7], 8: [7]}, (7, 119): {2: [2, 3]}, (15, 7): {0: [0, 1]}}
# The same letters under other shape numbers, in mushafs drawn with another font. Checked by eye, pair by pair.
SAME = [((40,), (270,)), ((118,), (332,)), ((135,), (419,)), ((280, 194), (383,)), ((143, 74), (474,)), ((449, 194), (624,)), ((0, 33), (60, 89)),
        ((2, 34), (60, 217)), ((0, 34), (60, 217)), ((0, 71), (60, 89)), ((30, 33), (246, 89)), ((294, 194), (498,)), ((550, 194), (678,)),
        ((100,), (200,)), ((0, 173), (60, 440)), ((522,), (284,)), ((4, 71), (60, 139)), ((0, 235), (60, 497)), ((143, 74), (610,)),
        ((550, 74), (770,)), ((33,), (71,)), ((2, 49), (60, 422)), ((179,), (60, 508)), ((139,), (33,)), ((478,), (681,)),
        ((9,), (50,)), ((5,), (76,)), ((0,), (5,)), ((35,), (14,))]
# Marks and letters that look the same but have several shape numbers (a dot, a fatha...). Measured: laid over each other as drawn
# on the page they cover at least 94.5% of each other, at the same height. A few letters a little wider were added by eye.
# A shape's number is its place by how often it is used, so a changed mushaf file can renumber shapes: check the numbers here after each.
ALIKE = [tuple(map(tuple, p)) for p in json.load(open(pathlib.Path(__file__).with_name("alike.json")))]
# As-Susi in 26:193: the same shapes as others, but the shadda is on another letter. All the other words whose shapes come in another
# order were drawn and looked at: this is the only one that differs.
MOVED = {(0, 115, 0, 134, 47, 38)}
Bag = collections.Counter


def load(book):
    """{surah: [(place in the Hafs count, number, [letters of each word])]}"""
    out = collections.defaultdict(list)
    for s, v, n, words in json.load(open(f"{folder}/{book}.json")):
        out[s].append((v, n, [tuple(c for c in w if c not in PAUSE) for w in words]))
    return out


def spelling():
    out = collections.defaultdict(list)
    q = "select surahNo, ayahNo, wordText from word_statistics order by 1, 2, wordNo"
    for s, a, w in sqlite3.connect(f"file:{database}?mode=ro", uri=True).execute(q):
        out[int(s), int(a)].append(w)
    return out


def near(a, b):
    return 2 * sum((a & b).values()) / (a.total() + b.total() or 1)


def align(a, b):
    """The best pairs in order, as {place in a: [places in b]}."""
    n, k = len(a), len(b)
    score, way = [[0] * (k + 1) for _ in range(n + 1)], {}
    for i in range(n - 1, -1, -1):
        for j in range(k - 1, -1, -1):
            pair = -1
            if n <= 12 or abs(i / n - j / k) <= 0.35:
                q = near(a[i], b[j])
                pair = score[i + 1][j + 1] + q + 0.05 if q >= 0.15 else -1
            score[i][j] = best = max(pair, score[i + 1][j], score[i][j + 1])
            way[i, j] = "pair" if best == pair else "a" if best == score[i + 1][j] else "b"
    pairs, i, j = [], 0, 0
    while i < n and j < k:
        w = way[i, j]
        if w == "pair":
            pairs.append((i, j))
        i, j = i + (w != "b"), j + (w != "a")
    out = {i: [j] for i, j in pairs}
    for (i0, j0), (i1, j1) in itertools.pairwise([(-1, -1), *pairs, (n, k)]):
        left, right = range(i0 + 1, i1), range(j0 + 1, j1)
        if left and len(left) == len(right):  # between two matches, as many words on both sides
            out.update({i: [j] for i, j in zip(left, right)})
            continue
        for j in right:  # a piece of the word beside it, if that makes the two more alike
            best = max(((near(a[i], sum((b[x] for x in out[i]), Bag()) + b[j]) - near(a[i], sum((b[x] for x in out[i]), Bag())), i)
                        for i in {i0, i1} if i in out), default=(0, 0))
            if best[0] > 0:
                out[best[1]].append(j)
    return {i: sorted(js) for i, js in out.items()}


def match(book):
    """(places that do not pair one to one, letters of each Hafs word in this mushaf, words without a match)"""
    hafs, here, text = load(10), load(book), spelling()
    other, drawn, lost = {}, {}, []
    for s in range(1, 115):
        before = 0
        for end in sorted({v for v, _, _ in hafs[s]} & {v for v, _, _ in here[s]}):
            ours = [(n, words) for v, n, words in hafs[s] if before < v <= end]
            theirs = [w for v, _, words in here[s] if before < v <= end for w in words]
            before = end
            flat, wanted = [], []  # drawn Hafs words, and for each word of the text its pieces among them
            for n, words in ours:
                for i in range(len(text[s, n])):
                    odd = HAND.get((s, n), {})  # after an odd word the count of pieces has moved
                    pieces = odd.get(i) or [i + (len(words) - len(text[s, n]) if odd and i > max(odd) else 0)]
                    wanted.append((n, i, [len(flat) + p for p in pieces]))
                assert len(words) == len(text[s, n]) or (s, n) in HAND, (s, n)
                flat += words
            pairs = align([Bag(w) for w in flat], [Bag(w) for w in theirs]) if theirs else {}
            places = [sorted({j for p in ps for j in pairs.get(p, [])}) for _, _, ps in wanted]
            if places != [[i] for i in range(len(theirs))]:
                other[f"{s}:{ours[0][0]}"] = places
            for (n, i, _), js in zip(wanted, places):
                if js:
                    drawn[s, n, i] = tuple(c for j in js for c in theirs[j])
                else:
                    lost.append((s, n, i))
    return book, other, drawn, lost


def changes(a, b):
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    return [(a[i1:i2], b[j1:j2]) for t, i1, i2, j1, j2 in ops if t != "equal"]


def same(a, b, rules):
    """Nothing but known widths of the same letters, or the same shapes drawn in another order."""
    left = [p for p in changes(a, b) if p not in rules]
    if a in MOVED or b in MOVED:
        return not left
    return Bag(c for p in left for c in p[0]) == Bag(c for p in left for c in p[1])


def widths(drawn, text):
    """Changes of letters that do not change the word: learned from words Hafs spells the same and draws in more than one way."""
    ways = collections.defaultdict(Bag)
    for (s, n, i), w in drawn.items():
        if (s, n) not in HAND:
            ways[text[s, n][i]][w] += 1
    seen = Bag()
    for w in ways.values():
        for a, b in itertools.combinations(w, 2):
            c = changes(a, b)
            if len(c) <= 2:
                for p in c:
                    seen[p] += 1
                    seen[p[::-1]] += 1
    rules = {p for p, n in seen.items() if n >= 2 and all(p)}  # a mark more or less is a difference
    bare, first = collections.defaultdict(list), {}
    for t, w in ways.items():
        for q in w:
            if q not in first:
                first[q] = t
                bare[re.sub(r"[^\u0621-\u064a]|\u0640", "", t)].append(q)
    for same in bare.values():  # a change that would make two different words of Hafs look alike is not used
        for a, b in itertools.combinations(same, 2):
            c = changes(a, b)
            if first[a] != first[b] and c and all(p in rules for p in c):
                worst = min(c, key=lambda p: seen[p])
                rules -= {worst, worst[::-1]}
    rules |= {q for p in SAME + ALIKE for q in (p, p[::-1])}
    alike = [(first[a], first[b], changes(a, b)) for same in bare.values() for a, b in itertools.combinations(same, 2)
             if first[a] != first[b] and all(p in rules for p in changes(a, b))]
    assert not alike, ("different words look alike", alike)
    return rules


def main():
    text, hafs = spelling(), load(10)
    with Pool() as pool:
        got = {b: (o, d, l) for b, o, d, l in pool.imap_unordered(match, BOOKS)}
    rules, cache, kinds, word = widths(got[10][1], text), {}, {}, []
    for s in range(1, 115):
        for _, n, _ in hafs[s]:
            for i in range(len(text[s, n])):
                row = tuple(got[b][1].get((s, n, i)) for b in BOOKS)
                if row not in cache:
                    groups, name = [], ""
                    for w in row:
                        if w is None:
                            name += "."
                            continue
                        at = next((k for k, g in enumerate(groups) if any(same(w, x, rules) for x in g)), None)
                        if at is None:
                            at = len(groups)
                            groups.append([])
                        groups[at].append(w)
                        name += chr(97 + at)
                    cache[row] = kinds.setdefault(name, len(kinds))
                word.append(cache[row])
    start, n = {}, 0
    for s in range(1, 115):
        for _, a, _ in hafs[s]:
            start[f"{s}:{a}"] = n
            n += 1
    count = [len(text[s, a]) for s in range(1, 115) for _, a, _ in hafs[s]]
    other = {b: {start[k]: v for k, v in got[b][0].items()} for b in BOOKS}
    json.dump({"books": BOOKS, "count": count, "other": other, "kinds": list(kinds), "word": word}, open(target, "w"), separators=(",", ":"))
    for b in BOOKS:
        print(b, "groups not one to one", len(got[b][0]), "words without a match", len(got[b][2]), got[b][2][:8])
    print(len(word), "words,", len(kinds), "patterns,", sum(max(kinds_) == "a" for kinds_ in (list(kinds)[w] for w in word)), "drawn alike everywhere")


if __name__ == "__main__":
    main()
