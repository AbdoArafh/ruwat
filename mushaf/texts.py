"""Makes the tafsir and translation files: python3 mushaf/texts.py quran.db QURANENC_DIR shared qiraat.json.gz

quran.db      the Tafsir Center for Quranic Studies database, CC BY 4.0
              https://huggingface.co/datasets/tafsircenter/tafsir-mcp-data
QURANENC_DIR  list.json   from https://quranenc.com/api/v1/translations/list/en
              KEY-N.json  from https://quranenc.com/api/v1/translation/sura/KEY/N for each KEY below and N = 1..114

qiraat.json.gz  from https://quranpedia.net/dumps, free for use inside apps: https://api.quranpedia.net/dumps/LICENSE.md

Writes shared/texts.json and shared/texts/ID/N.bin. Every .bin holds the texts of some ayat, one after another in the
order of the Hafs mushaf, as deflated JSON. `null` means the same text as the ayah before it: the author explained them
together. In words/ each file has six lists (see words()), each with a list per ayah. Inside a text, \\u0001...\\u0002 is a footnote and \\u0003...\\u0004 is a word the author marked.
No word is changed. Only web page codes, empty lines and page-joining codes are taken out.
"""
import gzip, hashlib, json, pathlib, re, shutil, sqlite3, sys, zlib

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
ENDS = json.loads((pathlib.Path(__file__).parent / "baghawi_ends.json").read_text())["ends"]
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
    # Excel keeps 32,767 characters in a cell. Four passages lost their ends there; baghawi_ends.json completes them.
    for k in [k for k, t in got.items() if len(t) == 32767]:
        keep, rest = ENDS[f"{k[0]}:{k[1]}"]
        got[k] = got[k][:keep] + rest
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


def words():
    """Per ayah, per word: [meaning, grammar, form, root, readings, note on the readings].

    Readings are "" when all readers agree, else the lines "@readers/how" for stopping on the word, then those for
    joining it to the next under their own title. The words on agreement are left out; the app says it."""
    q = """select m.surahNo, m.ayahNo, m.meaning, i.irabMushakkal, f.sarf, w.root, q.content, q.note from word_content_meaning m
           join word_content_irab i using (surahNo, ayahNo, wordNo) join word_content_sarf f using (surahNo, ayahNo, wordNo)
           join word_statistics w using (surahNo, ayahNo, wordNo) join qeraat_info q using (surahNo, ayahNo, wordNo)
           order by cast(m.surahNo as int), cast(m.ayahNo as int), cast(m.wordNo as int), q.rowid"""
    got = {k: [] for k in AYAT}
    for s, a, meaning, grammar, form, root, readings, note in db.execute(q):
        parts = re.split(r"\s*---[{\[﴿]?([^{}\[\]\n-]+?)[}\]]?---\s*", readings.strip().strip('"').strip())
        say = "" if parts[0].strip(" .") == AGREE else parts[0].strip()
        for title, text in zip(parts[1::2], parts[2::2]):
            if text.strip(" .") != AGREE:
                say += f"\n#{title}\n{text.strip()}"
        got[int(s), int(a)].append([(x or "").strip() for x in (meaning, grammar, form, root, say, note)])
    # One note is filed under the wrong word: 50:35 has two for its third word, and 43:20 has none for its third.
    # The second is word for word the note of 14 other places of the word 43:20 has there.
    twice, lacks = got[50, 35], got[43, 20]
    same = """select count(*) from qeraat_info q join word_statistics w using (surahNo, ayahNo, wordNo) where q.content =
              (select content from qeraat_info where surahNo=50 and ayahNo=35 and wordNo=3 order by rowid desc limit 1)
              and w.wordText = (select wordText from word_statistics where surahNo=43 and ayahNo=20 and wordNo=3)"""
    assert len(twice) == 7 and len(lacks) == 14 and db.execute(same).fetchone()[0] == 14, "the source changed"
    moved = twice.pop(3)
    q = """select m.meaning, i.irabMushakkal, f.sarf, w.root from word_content_meaning m
           join word_content_irab i using (surahNo, ayahNo, wordNo) join word_content_sarf f using (surahNo, ayahNo, wordNo)
           join word_statistics w using (surahNo, ayahNo, wordNo) where surahNo=43 and ayahNo=20 and wordNo=3"""
    lacks.insert(2, [*db.execute(q).fetchone(), moved[4], ""])
    # 40 notes say that some readers have imala in the present tense (yasha', nasha'...). No reader has: it is only in the
    # past, sha'a, and the mushafs draw it so. Found by the notes themselves, confirmed by the project owner. Only the claim
    # is taken out; nothing is put in.
    wrong = 0
    for (s, a), words in got.items():
        spelled = [w for w, in db.execute("select wordText from word_statistics where surahNo=? and ayahNo=? order by wordNo", (s, a))]
        for w, note in zip(spelled, words, strict=True):
            if re.fullmatch("[ينتأ]شاء(ون)?", re.sub(r"[^\u0621-\u064a]", "", w)) and "إمال" in note[4]:
                stop, *rest = note[4].split("\n#")
                stop = re.sub(r"@[^@/]*/ ?قرأ بالإمالة، مع تحقيق الهمزة\.\s*", "", stop)
                stop = stop.replace("قرأ بالإمالة مع تحقيق", "قرأ بتحقيق").replace("قرؤوا بالفتح مع تحقيق", "قرؤوا بتحقيق")
                note[4] = "\n#".join([stop, *rest])
                assert "إمال" not in note[4] and "الفتح" not in stop, (s, a, note[4])
                wrong += 1
    assert wrong == 40, (wrong, "the source changed")
    # 41 of the 56 notes on sha'a leave out the imala, which the other 15 have, all in the same words. Al-Nashr (2:59-60) has
    # it wherever the word comes, and so do the mushafs. The 41 get the words of the 15 for stopping; approved by the owner.
    past = [(note, w) for (s, a), words in got.items() for note, (w,) in
            zip(words, db.execute("select wordText from word_statistics where surahNo=? and ayahNo=? order by wordNo", (s, a)), strict=True)
            if re.sub(r"[^\u0621-\u064a]", "", w) == "شاء"]
    full = [n[4].split("\n#")[0] for n, _ in past if "إمال" in n[4]]
    assert len(past) == 56 and len(full) == 15 and len(set(full)) == 1, (len(past), len(full), "the source changed")
    for note, _ in past:
        note[4] = "\n#".join([full[0], *note[4].split("\n#")[1:]])
    assert sum(map(len, got.values())) == 77432 and all(got.values())
    return [got[k] for k in AYAT]


AGREE = "لا خلاف بين القراء في هذا الموضع"
folder, listed = out / "texts", []
shutil.rmtree(folder, ignore_errors=True)


def store(row, texts, turn=lambda t: t):
    """Cuts the texts of all ayat in pieces and lists them."""
    (folder / row["id"]).mkdir(parents=True)
    length = lambda t: len(t if isinstance(t, str) else json.dumps(t, ensure_ascii=False)) if t else 0
    # ponytail: size is guessed from the letters, not measured; pieces come out within about a third of PIECE
    whole = len(pack(turn(texts))) / max(1, sum(map(length, texts)))
    pieces, start, size = [], 0, 0
    for i, t in enumerate(texts + [""]):
        n = length(t) * whole
        # a new piece never starts with null, so that each can be read alone
        if i == len(texts) or (size + n / 2 > PIECE and t is not None and i > start):
            body = pack(turn(texts[start:i]))
            (folder / row["id"] / f"{len(pieces)}.bin").write_bytes(body)
            pieces.append([start, len(body), hashlib.sha256(body).hexdigest()[:32]])
            start, size = i, 0
        size += n
    # the folder on the website carries this, so two versions never mix
    row["key"] = hashlib.sha256("".join(p[2] for p in pieces).encode()).hexdigest()[:10]
    row["pieces"] = pieces
    listed.append(row)
    print(f"{row['id']:13} {len(pieces):3} files {sum(p[1] for p in pieces) / 1e6:6.2f} MB, largest {max(p[1] for p in pieces) // 1000} KB, "
          f"{texts.count(None)} shared, {sum(t is not None and not t for t in texts)} empty")


for id_, lang, ar, en, by_ar, by_en, place in BOOKS:
    texts = center(place) if "." in place else quranenc(place)
    row = {"id": id_, "lang": lang, "ar": ar, "en": en, "byAr": by_ar, "byEn": by_en}
    if "." not in place:
        row["version"] = version[place]
        row["url"] = f"https://quranenc.com/en/browse/{place}"
    store(row, [None if i and t == texts[i - 1] and AYAT[i][0] == AYAT[i - 1][0] else t for i, t in enumerate(texts)])


def ways():
    """Per ayah, null-free: "" or a list of [place, [[how, narrators]...], narrators the source leaves out]."""
    names = ["قالون", "ورش", "البزي", "قنبل", "الدوري عن أبي عمرو", "السوسي", "هشام", "ابن ذكوان", "شعبة", "حفص", "خلف عن حمزة", "خلاد", "أبو الحارث",
             "الدوري عن الكسائي", "ابن وردان", "ابن جماز", "رويس", "روح", "إسحاق", "إدريس"]
    readers = ["نافع", "ابن كثير", "أبو عمرو", "ابن عامر", "عاصم", "حمزة", "الكسائي", "أبو جعفر", "يعقوب", "خلف العاشر"]

    def who(ids):  # both narrators of a reader are named by the reader
        return "، ".join(n for i, r in enumerate(readers) for n in ([r] if {2 * i + 1, 2 * i + 2} <= ids else [names[x - 1] for x in (2 * i + 1, 2 * i + 2) if x in ids]))

    # Places where the source files the readings under a wrong word or names wrong narrators. The dots of the mushafs and the notes
    # of the Tafsir Center both contradict it. They are left out, not corrected.
    wrong = {(2, 34, 1), (3, 81, 4), (3, 93, 3), (3, 187, 2), (3, 187, 3), (4, 165, 1), (5, 48, 4), (23, 69, 1), (30, 9, 2), (59, 8, 2)}  # surah, ayah, place in its list
    source, left = json.loads(gzip.open(sys.argv[4]).read()), set()
    got = {k: "" for k in AYAT}
    for x in source["data"]:
        rows = []
        for i, w in enumerate(x["qiraat"]):
            if (place := (x["surah"], x["ayah"], i + 1)) in wrong:
                left.add(place)
                continue
            sets = [(min(ids), re.sub(r"\s+", " ", q["qiraa_text"]).strip(), ids) for q in w["qiraat"] if (ids := {r["rawi"]["id"] for r in q["rewayat"]})]
            assert all(ids <= set(range(1, 21)) for *_, ids in sets) and len(sets) > 1
            rows.append([w["ayah_word"].strip(), [[how, who(ids)] for _, how, ids in sorted(sets, key=lambda s: s[:2])], who(set(range(1, 21)) - set().union(*(s[2] for s in sets)))])
        got[x["surah"], x["ayah"]] = rows
    assert len(got) == 6236 and left == wrong, (wrong - left, "the source changed")
    return source["license"]["version"], [got[k] for k in AYAT]


version_, texts = ways()
store({"id": "ways", "lang": "qiraat", "ar": "القراءات العشر", "en": "The ten readings", "byAr": "موقع الموسوعة القرآنية", "byEn": "Quranpedia",
       "version": version_, "url": "https://quranpedia.net", "site": "quranpedia.net"}, texts)
store({"id": "words", "lang": "word", "ar": "معاني الكلمات وإعرابها", "en": "Word by word", "byAr": CENTER[0], "byEn": CENTER[1]}, words(),
      lambda ayat: [[[w[k] for w in a] for a in ayat] for k in range(6)])  # all meanings, then all grammar...: smaller
(out / "texts.json").write_text(json.dumps(listed, ensure_ascii=False, separators=(",", ":")) + "\n")
