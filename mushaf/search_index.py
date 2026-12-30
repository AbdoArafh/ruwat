"""Makes the search index: python3 search_index.py TEXTS BOUNDARIES_JSON OUTPUT

TEXTS is data/mushaf from https://github.com/quran-ws/quran-text: the King Fahd Complex texts of
seven riwayat, one JSON file each. BOUNDARIES_JSON is the same
file ayat.py uses. OUTPUT is shared/search.json.

The index holds bare letters for finding an ayah. It is never shown as Quran text: the apps draw
every result from the mushaf pages.

  ayat     per surah, the Hafs ayat, words separated by spaces, in everyday spelling. Where the
           mushaf spells a word differently, that spelling follows after a slash.
  others   per riwayah, the words whose letters differ from Hafs:
           [first Hafs word, how many Hafs words are replaced, "the words instead"]
  inner    where other counts end an ayah inside a Hafs ayah: "surah:ayah" → {place: word number}.
           Place is the number that shared/ayat.json uses, and the word is the last one before the end.
"""
import difflib, json, re, sys

OTHERS = ["shubah", "duri", "susi", "bazzi", "qalun", "warsh"]
LETTERS = "ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي"


def letters(word, dagger=""):
    """Letters only. A dagger alef becomes `dagger`; above a yaa it is only a sign of how the yaa sounds."""
    word = re.sub("[ٱ\u0870-\u0882]", "ا", word)
    word = word.replace("ے", "ي").replace("ۑ", "ي").replace("ٮ", "ي").replace("\u0654", "ء").replace("ئ\u0655", "ئ")
    word = re.sub("([ىي])[^" + LETTERS + "\u0670]*\u0670", "ى", word).replace("\u0670", dagger)
    return re.sub("[^" + LETTERS + "]", "", word)


def same(word):
    """Two words with the same result differ only in spelling, not in what is read."""
    word = re.sub("[أإآ]", "ا", letters(word, "ا")).replace("ؤ", "و").replace("ئ", "ي").replace("ى", "ي").replace("ة", "ه").replace("ء", "")
    return re.sub("([اوي])\\1+", "\\1", word)


folder, bounds, output = sys.argv[1:]
load = lambda name: json.load(open(f"{folder}/{name}.json", encoding="utf-8"))
hafs = load("hafs")
words, plain = hafs["words"], hafs["rasm_imlai"]
surahs, ayat = hafs["surah_starts"] + [len(words)], hafs["ayah_starts"] + [len(words)]
assert len(surahs) == 115 and len(ayat) == 6237

lines = []
for s in range(114):
    lines.append([])
    for a, b in zip(ayat, ayat[1:]):
        if surahs[s] <= a < surahs[s + 1]:
            row = []
            for i in range(a, b):
                everyday, mushaf = letters(plain[i] or "") or letters(words[i], "ا"), letters(words[i])
                assert everyday and mushaf
                row.append(everyday if everyday == mushaf else f"{everyday}/{mushaf}")
            lines[-1].append(" ".join(row))

others = {}
for name in OTHERS:
    data = load(name)
    theirs, starts = data["words"], data["surah_starts"] + [len(data["words"])]
    found = []
    for s in range(114):
        x = [same(w) for w in words[surahs[s]:surahs[s + 1]]]
        y = [same(w) for w in theirs[starts[s]:starts[s + 1]]]
        for kind, a, b, c, d in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if kind == "equal" or "".join(x[a:b]) == "".join(y[c:d]):
                continue
            pairs = [(a + i, 1, c + i, 1) for i in range(b - a)] if b - a == d - c else [(a, b - a, c, d - c)]
            for at, n, start, m in pairs:
                new = []
                for w in theirs[starts[s] + start:starts[s] + start + m]:
                    e, k = letters(w, "ا"), letters(w)
                    new.append(e if e == k else f"{e}/{k}")
                found.append([surahs[s] + at, n, " ".join(new)])
    others[name] = found
    print(name, len(found), "places differ;", " ".join(f"{'+'.join(letters(w) for w in words[a:a+n]) or '-'}→{t or '-'}" for a, n, t in found[:12]))

# Texts whose ayat end inside a Hafs ayah settle which word is meant when the ayah has it more than once.
ends = set()
for name in OTHERS:
    data = load(name)
    theirs, starts = data["words"], data["surah_starts"] + [len(data["words"])]
    last = {i - 1 for i in data["ayah_starts"][1:]}
    for s in range(114):
        x, y = [same(w) for w in words[surahs[s]:surahs[s + 1]]], [same(w) for w in theirs[starts[s]:starts[s + 1]]]
        for _, a, b, c, d in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            ends.update(surahs[s] + min(max(b - 1, a), a + i - c) for i in range(c, d) if starts[s] + i in last)

inner = {}
for s, points in json.load(open(bounds, encoding="utf-8"))["surahs"].items():
    first = ayat.index(surahs[int(s) - 1])
    for a, point in points.items():
        start, stop, after = ayat[first + int(a) - 1], ayat[first + int(a)], -1
        listed = point.get("internal", [])
        for i, q in enumerate(listed):
            bare = lambda w: same(w).replace("ا", "")
            hits = [w - start for w in range(start, stop) if same(words[w]) == same(q["word"]) and w - start > after]
            hits = hits or [w - start for w in range(start, stop) if bare(words[w]) == bare(q["word"]) and w - start > after]
            sure = [w for w in hits if start + w in ends]
            assert hits, ("word not found", s, a, q["word"])
            if len(hits) > 1 and len(sure) != 1:
                print("check", f"{s}:{a}", q["word"], hits, sure, q["counted_by"])
            after = (sure or hits)[0]
            inner.setdefault(f"{s}:{a}", {})[f"{round((i + 1) / (len(listed) + 1), 3)}"] = after
print(sum(map(len, inner.values())), "places inside Hafs ayat")

json.dump({"ayat": lines, "others": others, "inner": inner}, open(output, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
