"""Makes the search index: python3 search_index.py TEXTS BOUNDARIES_JSON WORDS_FOLDER OUTPUT

TEXTS is data/mushaf from https://github.com/quran-ws/quran-text: the King Fahd Complex texts of
seven riwayat, one JSON file each. BOUNDARIES_JSON is the same
file ayat.py uses. WORDS_FOLDER is made by `words_dump.js BUILD WORDS_FOLDER places`. OUTPUT is shared/search.json.

The other thirteen riwayat have no published text we may use. Their letters are read from their own pages: page_letters.py.

The index holds bare letters for finding an ayah. It is never shown as Quran text: the apps draw
every result from the mushaf pages.

  ayat     per surah, the Hafs ayat, words separated by spaces, in everyday spelling. Where the
           mushaf spells a word differently, that spelling follows after a slash.
  others   per riwayah, the words whose letters differ from Hafs:
           [first Hafs word, how many Hafs words are replaced, "the words instead"]
  inner    where other counts end an ayah inside a Hafs ayah: "surah:ayah" → {place: word number}.
           Place is the number that shared/ayat.json uses, and the word is the last one before the end.
"""
import collections, difflib, functools, json, pathlib, re, sys

from page_letters import Pages

OTHERS = ["shubah", "duri", "susi", "bazzi", "qalun", "warsh"]
SHARED = pathlib.Path(__file__).parent.parent / "shared"
LETTERS = "ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي"


@functools.cache
def letters(word, spoken=False):
    """Letters only, as the mushaf writes them, or as they are spoken and written today: with the dagger alef as an alef."""
    word = re.sub("[ٱ\u0870-\u0882]", "ا", word).replace("\u06e8", "ن")
    word = word.replace("ے", "ي").replace("ۑ", "ي").replace("ٮ", "ي").replace("\u0654", "ء").replace("ئ\u0655", "ئ")
    # a dagger on the yaa itself is how the yaa sounds, but after a yaa with a fatha (or its imalah) it is an alef of its own
    word = re.sub("[ىي]([^" + LETTERS + "\u064e\u065c\u06ea\u06ed\u0670]*)\u0670", "ى\\1" + ("\u0670" if spoken else ""), word)
    word = re.sub("(?<=[\u064e\u065c\u06ea])ي$", "ى", word)  # a last yaa after a fatha, with no mark of its own: an alef, or its imalah
    if spoken:
        word = re.sub("ى([^" + LETTERS + "\u0670]*)\u0670(?=.*[" + LETTERS + "])", "ا\\1", word)  # inside a word it is written as an alef
        word = re.sub("ى([^" + LETTERS + "\u0670]*)\u0670", "ى\\1", word)
        word = re.sub("ى(?=.*[" + LETTERS + "])", "ئ", word).replace("\u0670", "ا")
    return re.sub("[^" + LETTERS + "]", "", word)


@functools.cache
def same(word):
    """Two words with the same result differ only in spelling, not in what is read."""
    word = re.sub("[أإآ]", "ا", letters(word, True)).replace("ؤ", "و").replace("ئ", "ي").replace("ى", "ي").replace("ة", "ه").replace("ء", "")
    return re.sub("([اوي])\\1+", "\\1", word)


folder, bounds, drawn, output = sys.argv[1:]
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
                everyday, mushaf = letters(plain[i] or "") or letters(words[i], True), letters(words[i])
                assert everyday and mushaf
                row.append(everyday if everyday == mushaf else f"{everyday}/{mushaf}")
            lines[-1].append(" ".join(row))

# Per Hafs word, the word that stands there in each published text: one, none, or more.
published = {10: words}
riwayat = json.load(open(SHARED / "riwayat.json", encoding="utf-8"))
book = {r["text"]: r["book"] for r in riwayat}
for name in OTHERS:
    data = load(name)
    theirs, starts, placed = data["words"], data["surah_starts"] + [len(data["words"])], [""] * len(words)
    for s in range(114):
        x = [same(w) for w in words[surahs[s]:surahs[s + 1]]]
        y = [same(w) for w in theirs[starts[s]:starts[s + 1]]]
        for _, a, b, c, d in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            here = theirs[starts[s] + c:starts[s] + d]
            if b - a == d - c:
                placed[surahs[s] + a:surahs[s] + b] = here
            elif b > a:
                placed[surahs[s] + a] = " ".join(here)
            else:  # an added word
                placed[surahs[s] + a - 1] += "".join(" " + w for w in here)
    published[book[name]] = placed

pages, others = Pages(drawn, json.load(open(SHARED / "words.json"))), {}
for name in dict.fromkeys(r["text"] for r in riwayat if r["text"] != "hafs"):
    if name in OTHERS:
        text, how = published[book[name]], "published"
    else:
        text, how = pages.text(book[name], published)
        how = dict(collections.Counter(how))
    others[name] = []
    for i, w in enumerate(text):
        ends = letters(w, True)[-1:] + letters(words[i], True)[-1:]  # قضي and قضى, نعمة and نعمه
        if i >= ayat[1] and (same(w) != same(words[i]) or ends in ("ىي", "يى", "ةه", "هة")):  # the basmalah of al-Fatihah is not an ayah for all
            others[name].append([i, 1, " ".join(e if e == k else f"{e}/{k}" for e, k in ((letters(t, True), letters(t)) for t in w.split()))])
    print(name, len(others[name]), "places differ from Hafs;", how)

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
