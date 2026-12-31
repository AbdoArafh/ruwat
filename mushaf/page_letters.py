"""The letters of the riwayat that have no published text, read from their own mushaf pages, for the search index only.

Nothing here is typed or guessed. Every letter shape in the mushafs has a fixed number, and shape_letters.json says which
letters it draws. That table was learned from the riwayat that do have a published text: 541,988 words whose letters are
known, 99.96% of which read the same from the page. The few shapes that only other mushafs use were named by eye.

For each word of a mushaf without a text, the first of these that fits:
  alike, letters   the same letters as this word in a riwayah with a text, or drawn just like it (words.json): that text
  elsewhere        the same letters as a word somewhere else in a published text
  page             none of these: the letters as the page draws them, with the hamza of the Hafs word where the letters are the same

shape_letters.json: A alef, a dagger alef, Y yaa with dots, Z without dots (also the seat of a hamza), otherwise the letter itself. Marks have no letters.
"""
import collections, difflib, functools, json, pathlib, re

PAUSE = {82, 87, 167, 389, 475, 490, 514, 527, 556, 589, 737, 829}
KASRA = {3, 9, 50, 54, 68, 81, 95, 104, 109, 156, 178, 197, 219, 220, 259, 477}  # the kasras before a last yaa, learned from the published texts too
LETTERS = {int(k): v for k, v in json.load(open(pathlib.Path(__file__).with_name("shape_letters.json"), encoding="utf-8")).items()}


@functools.cache
def bare(word):
    """A published word in the alphabet of shape_letters.json."""
    word = re.sub("[ٱ\u0870-\u0882أإآا]", "A", word).replace("ؤ", "و").replace("\u06e8", "ن")
    word = re.sub("(?<=[\u064e\u065c\u06ea])[يى]$", "ى\u0670", word)  # a last yaa after a fatha, with no mark of its own: an alef, or its imalah
    word = re.sub("[يىئےۑٮ](?=[^ء-ي\u064e\u065c\u06ea\u06edAY]*\u0670)|[ىئٮ]|[يےۑ](?![^ ]*[Aء-ي])", "Z", word)
    return re.sub("[^AYZaبةتثجحخدذرزسشصضطظعغفقكلمنهو]", "", re.sub("[يےۑ]", "Y", word).replace("\u0670", "a"))


@functools.cache
def key(letters):
    """Two words with the same key differ only in spelling."""
    # Inside a word a small alef over a yaa without dots is an alef: Ibraham, not Ibrahim. After a first alef that yaa is the seat of a hamza.
    letters = re.sub("(?<!^A)Za(?=.)", "A", letters).replace("Za", "Y").replace("Z", "Y").replace("a", "A").replace("ة", "ه")
    return re.sub("([AYو])\\1+", "\\1", letters)


def alike(a, b):
    """The same letters, even if a meem that hangs from the next letter was drawn after it."""
    return a == b or sorted(a) == sorted(b) and a.replace("م", "") == b.replace("م", "")


def read(word):
    """The letters of a drawn word. The PDFs draw a word in pieces, each from left to right."""
    pieces = []
    for shape, x, y in word:
        if shape not in PAUSE:
            if pieces and x >= pieces[-1][-1][1] - 30 and abs(y - pieces[-1][-1][2]) < 600:
                pieces[-1].append((shape, x, y))
            else:
                pieces.append([(shape, x, y)])
    pieces.sort(key=lambda p: -p[0][1])
    shapes = [shape for p in pieces for shape, _, _ in reversed(p)]
    letters = "".join(LETTERS[shape] for shape in shapes)
    at = max((i for i, shape in enumerate(shapes) if LETTERS[shape]), default=0)
    return letters[:-1] + "Y" if letters.endswith("Z") and shapes[at - 1] in KASRA else letters


def clash(page, text):
    """A last yaa on one side and a last alef, written as a yaa, on the other: قضي and قضى. A small alef that the page only leaves out does not count."""
    return page.endswith("Za") and text.endswith("Z") or page.endswith("Y") and text.endswith("Za")


@functools.cache
def near(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


class Pages:
    def __init__(self, folder, words):
        """folder: words_dump.js with places. words: shared/words.json"""
        self.folder, self.match, self.start = folder, words, [0]
        for n in words["count"]:
            self.start.append(self.start[-1] + n)
        self.hafs, self.dictionary = self.load(10), {}
        self.ayah = {(s, int(v)): i for i, (s, v, _, _) in enumerate(self.hafs)}
        self.hafs_letters = ["".join(w) for w in self.drawn(10)]

    def load(self, book):
        return json.load(open(f"{self.folder}/{book}.json"))

    def drawn(self, book):
        """Per Hafs word, the letters of the words that stand for it in this mushaf. A piece words.json could not match goes to the word beside it, an added word to the one before."""
        hafs = self.hafs_letters if book != 10 else collections.defaultdict(str)
        out, places = [[] for _ in range(self.start[-1])], self.match["other"].get(str(book), {})
        ours, theirs = collections.defaultdict(set), collections.defaultdict(list)
        for s, v, _, _ in self.hafs:
            ours[s].add(v)
        for s, v, _, words in self.load(book):
            theirs[s].append((v, words))
        for s in range(1, 115):
            before = 0
            for end in sorted(ours[s] & {v for v, _ in theirs[s]}):
                words = [read(w) for v, ws in theirs[s] if before < v <= end for w in ws]
                first, before = self.start[self.ayah[s, int(before) + 1]], end
                rows = [list(js) for js in places.get(str(self.start.index(first))) or [[i] for i in range(len(words))]]
                used = {j for js in rows for j in js}
                for j, w in enumerate(words):
                    if j not in used and w:  # a piece of the word it makes more like the Hafs word, or else an added word
                        beside = [i for i, js in enumerate(rows) if j - 1 in js or j + 1 in js]
                        beside += [i for i, js in enumerate(rows) if not js and {i - 1, i + 1} & set(beside)]
                        gain = lambda i: near("".join(words[k] for k in sorted(rows[i] + [j])), hafs[first + i]) - near("".join(words[k] for k in rows[i]), hafs[first + i])
                        best = max(beside, key=gain)
                        best = best if gain(best) > 0 else beside[0]
                        rows[best] = sorted(rows[best] + [j])
                        used.add(j)
                for i, js in enumerate(rows):
                    out[first + i] = [words[j] for j in js if words[j]]
        return out

    def text(self, book, published):
        """published: {book: one published word (or more, or none) per Hafs word}. Gives the same for this book, and how each was found."""
        kinds, place = self.match["kinds"], {b: i for i, b in enumerate(self.match["books"])}
        if not self.dictionary:
            self.known = {b: [key(bare(w)) for w in t] for b, t in published.items()}
            every = collections.defaultdict(collections.Counter)
            for t in published.values():
                for words in t:
                    for w in words.split():
                        every[key(bare(w))][w] += 1
            self.dictionary = {k: [w for w, _ in c.most_common()] for k, c in every.items()}
        drawn, out, how = self.drawn(book), [], []
        for i, pieces in enumerate(drawn):
            pattern = kinds[self.match["word"][i]]
            mine = pattern[place[book]]
            whole, last = key("".join(pieces)), "".join(pieces)
            known = lambda letters: next((w for w in self.dictionary.get(key(letters), ()) if not clash(letters, bare(w)) and letters.count("ة") == bare(w).count("ة")), None)
            same = next((b for b in published if mine != "." and pattern[place[b]] == mine), None)
            fits = [b for b in published if pieces and alike(whole, self.known[b][i]) and not clash(last, bare(published[b][i]))]
            close = next((b for b in fits if alike(last, bare(published[b][i]))), next((b for b in fits if last.count("ة") == bare(published[b][i]).count("ة")), None))
            if not close and self.known[10][i][:1] == "A" and published[10][i][0] == "ء" and re.sub("^(A.)A", r"\1", whole) == self.known[10][i]:
                close = 10  # the small alef belongs to the alef before that letter: a second hamza read softly
            if not pieces:
                out.append(""), how.append("none")
            elif close or same:
                out.append(published[close or same][i]), how.append("alike" if same else "letters")
            elif known(last):
                out.append(known(last)), how.append("elsewhere")
            else:
                found = [known(p) for p in pieces]
                out.append(" ".join(found) if all(found) else spell("".join(pieces), published[10][i]))
                how.append("elsewhere" if all(found) else "page")
        # two words the mushaf draws together stand with one of them, and the other has none
        for i in range(len(drawn) - 1):
            if not drawn[i] or not drawn[i + 1]:
                both = key("".join(drawn[i] + drawn[i + 1]))
                for t in published.values() if both else ():
                    if sorted(both) == sorted(key(bare(t[i] + t[i + 1]))):
                        out[i:i + 2], how[i:i + 2] = t[i:i + 2], ["letters"] * 2
                        break
        return out, how


def spell(letters, hafs):
    """Letters from the page as text. Where they are those of the Hafs word, its hamza is kept."""
    plain = list(zip([c for c in re.sub("[ٱ\u0870-\u0882]", "ا", hafs) if bare(c)], bare(hafs)))
    out = []
    for kind, a, b, c, d in difflib.SequenceMatcher(None, "".join(p for _, p in plain), letters, autojunk=False).get_opcodes():
        out += ["ى" if p + letters[c + i + 1:c + i + 2] in ("يa", "ےa") and l == "Z" else p for i, (p, l) in enumerate(plain[a:b])] if kind == "equal" else [letters[c:d].replace("A", "ا").replace("Y", "ي").replace("Z", "ى").replace("a", "\u0670")]
    return re.sub("ي(?=\u0670)", "ي\u064e", re.sub("(\u0670)ى$", r"\1ي", "".join(out)))
