"""Makes the tafsir and translation files: python3 mushaf/texts.py quran.db QURANENC_DIR shared

quran.db      the Tafsir Center for Quranic Studies database, CC BY 4.0
              https://huggingface.co/datasets/tafsircenter/tafsir-mcp-data
QURANENC_DIR  list.json   from https://quranenc.com/api/v1/translations/list/en
              KEY-N.json  from https://quranenc.com/api/v1/translation/sura/KEY/N for each KEY below and N = 1..114

Writes shared/texts.json and shared/texts/ID/N.bin. Every .bin holds the texts of some ayat, one after another in the
order of the Hafs mushaf, as deflated JSON. `null` means the same text as the ayah before it: the author explained them
together. Inside a text, \\u0001...\\u0002 is a footnote and \\u0003...\\u0004 is a word the author marked.
No word is changed. Only web page codes, empty lines and page-joining codes are taken out.
"""
import hashlib, json, pathlib, re, shutil, sqlite3, sys, zlib

PIECE = 90_000  # about this many bytes in one download
# id, language, name in Arabic and in English, who made it in Arabic and in English
CENTER = ("مركز تفسير للدراسات القرآنية", "Tafsir Center for Quranic Studies")
BOOKS = [
    ("muyassar", "ar", "الميسر", "Al-Muyassar", "مجمع الملك فهد", "King Fahd Complex", "tafsir_moyassar.tafsir"),
    ("mukhtasar", "ar", "المختصر", "Al-Mukhtasar", *CENTER, "QuranTafseer.Mukhtasarar"),
    ("saadi", "ar", "السعدي", "As-Saadi", "عبد الرحمن السعدي", "Abdurrahman as-Saadi", "tafsir_saadi.tafsir"),
    ("baghawi", "ar", "البغوي", "Al-Baghawi", "الحسين بن مسعود البغوي", "Al-Husayn al-Baghawi", "tafsir_baghawy.tafsir"),
    ("kathir", "ar", "ابن كثير", "Ibn Kathir", "إسماعيل بن كثير", "Ismail ibn Kathir", "tafsir_katheer.tafsir"),
    ("tabari", "ar", "الطبري", "At-Tabari", "محمد بن جرير الطبري", "Muhammad ibn Jarir at-Tabari", "tafsir_tabary.tafsir"),
    ("saheeh", "en", "صحيح إنترناشيونال", "Saheeh International", "مركز نور إنترناشيونال", "Noor International Center", "english_saheeh"),
    ("rowwad", "en", "رواد الترجمة", "Rowwad", "مركز رواد الترجمة", "Rowwad Translation Center", "english_rwwad"),
    ("hilali", "en", "الهلالي وخان", "Hilali and Khan", "تقي الدين الهلالي ومحسن خان", "Taqi-ud-Din al-Hilali and Muhsin Khan", "english_hilali_khan"),
    ("mukhtasar-en", "en", "المختصر بالإنجليزية", "Al-Mukhtasar", *CENTER, "QuranTafseer.Mukhtasaren"),
]
db = sqlite3.connect(f"file:{sys.argv[1]}?mode=ro", uri=True)
enc, out = pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
AYAT = [(s, a) for s, a in ((int(s), int(a)) for s, a in db.execute("select sura,aya from tafsir_moyassar"))]
AYAT.sort()
assert len(AYAT) == 6236
version = {t["key"]: t["version"] for t in json.loads((enc / "list.json").read_text())["translations"]}


def clean(t):
    t = re.sub(r"<br\s*/?>|\r\n?", "\n", t.replace("\ufeff", "")).replace("&nbsp;", " ")
    t = re.sub(r"</?(p|div)>", "\n", t)
    # codes left where two pages of the edition were joined
    t = re.sub(r"ممم بقية السابق ممم -\[\d+\]-_", "", t)
    # and a typist's comments
    t = re.sub(r"\[as\d\]", "", t.replace("[as1]أسانيد بدون هوامش [as2]هنا", ""))
    assert not re.search(r"<[a-z/]|&\w+;", t), t[:200]
    # Footnotes stand between these two signs. A few have lost one of them.
    t = re.sub(r"¬([^¬¥]*)¥", "\1\\1\2", t)
    t = re.sub(r"\(¬(?=[ )])", "(", t)
    t = re.sub(r"^([^¬¥\1]*)¥", "\1\\1\2", t)
    t = re.sub(r"¬([^\n\1\2]*)", "\1\\1\2", t)
    assert "¬" not in t and "¥" not in t, t[:200]
    return re.sub(r"[ \t]*\n\s*", "\n", t).strip()


def center(place):
    table, column = place.split(".")
    keys = ("surahNo", "ayahNo") if table == "QuranTafseer" else ("sura", "aya")
    got = {(int(s), int(a)): t or "" for s, a, t in db.execute(f"select {keys[0]},{keys[1]},{column} from {table}")}
    texts = [clean(got[k]) for k in AYAT]
    if column == "Mukhtasarar":  # _the words that are explained_
        texts = [re.sub(r"_([^_]*)_", "\3\\1\4", t).replace("_", "") for t in texts]
    return texts


def quranenc(key):
    got = {}
    for n in range(1, 115):
        for x in json.loads((enc / f"{key}-{n}.json").read_text())["result"]:
            text, notes = x["translation"].strip(), (x["footnotes"] or "").strip()
            parts = re.split(r"(?:^|\n)\s*\[(\d+)\]-?\s*", notes)
            by = dict(zip(parts[1::2], parts[2::2]))
            assert parts[0] == "" and re.findall(r"\[(\d+)\]", text) == list(by), (key, x["sura"], x["aya"], text, notes)
            got[int(x["sura"]), int(x["aya"])] = re.sub(r"\[(\d+)\]", lambda m: f"\1{by[m[1]].strip()}\2", text)
    assert sorted(got) == AYAT
    return [got[k] for k in AYAT]


def pack(texts):
    return zlib.compress(json.dumps(texts, ensure_ascii=False, separators=(",", ":")).encode(), 9)


folder, listed = out / "texts", []
shutil.rmtree(folder, ignore_errors=True)
for id_, lang, ar, en, by_ar, by_en, place in BOOKS:
    texts = center(place) if "." in place else quranenc(place)
    # Excel keeps 32,767 letters in a cell, so a text of exactly that length has lost its end before it reached us.
    raw = db.execute(f"select sura,aya,{place.split('.')[1]} from {place.split('.')[0]}").fetchall() if place.endswith(".tafsir") else []
    cut = sorted(AYAT.index((int(s), int(a))) for s, a, t in raw if len(t or "") == 32767)
    short = [None if i and t == texts[i - 1] and AYAT[i][0] == AYAT[i - 1][0] else t for i, t in enumerate(texts)]
    (folder / id_).mkdir(parents=True)
    # ponytail: size is guessed from the letters, not measured; pieces come out within about a third of PIECE
    whole = len(pack(short)) / max(1, sum(len(t or "") for t in short))
    pieces, start, size = [], 0, 0
    for i, t in enumerate(short + [""]):
        n = len(t or "") * whole
        # a new piece never starts with null, so that each can be read alone
        if i == len(short) or (size + n / 2 > PIECE and t is not None and i > start):
            body = pack(short[start:i])
            (folder / id_ / f"{len(pieces)}.bin").write_bytes(body)
            pieces.append([start, len(body), hashlib.sha256(body).hexdigest()[:32]])
            start, size = i, 0
        size += n
    row = {"id": id_, "lang": lang, "ar": ar, "en": en, "byAr": by_ar, "byEn": by_en}
    if "." not in place:
        row["version"] = version[place]
        row["url"] = f"https://quranenc.com/en/browse/{place}"
    if cut:
        row["cut"] = cut
    # the folder on the website carries this, so two versions never mix
    row["key"] = hashlib.sha256("".join(p[2] for p in pieces).encode()).hexdigest()[:10]
    row["pieces"] = pieces
    listed.append(row)
    print(f"{id_:13} {len(pieces):3} files {sum(p[1] for p in pieces) / 1e6:6.2f} MB, largest {max(p[1] for p in pieces) // 1000} KB, "
          f"{short.count(None)} shared, {sum(not t for t in texts)} empty, cut {cut}")
(out / "texts.json").write_text(json.dumps(listed, ensure_ascii=False, separators=(",", ":")) + "\n")
