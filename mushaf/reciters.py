#!/usr/bin/env python3
"""Lists the recitations of every riwayah, checked against the mushafs: shared/reciters.json.

    python3 reciters.py fetch FOLDER quran.db      # asks the Quranpedia API and the size of every ayah file, about 10 minutes
    python3 reciters.py build FOLDER quran.db

Nothing of the recordings is kept here. The app plays them from where they are published.
A recording does not always count the ayat as our mushaf of that riwayah does. For each surah, the count is found from
the number of ayat, and between two ways with the same number, from the lengths: a longer ayah must take longer to read.

Output, one row for each recording:
  id, r       its number in the API, and its place in riwayat.json
  files       "ayah": one file for each ayah, "surah": one for each surah
  ar en style way
  url         {s} and {a} stand for the surah and the ayah in three digits
  count       {surah: book}: the surahs counted as in the mushaf of another riwayah; "all" is the usual one
  kb or mb    the size of each surah, or about how much all of it is
  only        the surahs it has, when some are missing
  gone        {surah: [ayat without a file]}
  still       [surahs without the times of the ayat], or true for none at all
  times       where its times are, if not in the API
  upto        {surah: the last ayah it has}
  bare        [surahs without a file for the basmalah]
"""
import collections, json, math, pathlib, re, sqlite3, subprocess, sys

API = "https://api.quranpedia.net/v2/recitations"
NAMES = ("qalun warsh asbahani bazzi qunbul duri_an_abu_amr susi hisham ibn_dhakwan shubah hafs khalaf_an_hamzah khallad abu_al_harith "
         "duri_an_kisai ibn_wardan ibn_jammaz ruways rawh ishaq idris").split()
here = pathlib.Path(__file__).resolve().parent.parent / "shared"
step, folder, database = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
RIW = json.loads((here / "riwayat.json").read_text())
AYAT = json.loads((here / "ayat.json").read_text())["books"]
SURAHS = json.loads((here / "surahs.json").read_text())[:114]
ALL = range(1, 115)


def ends(book):
    """{surah: where each ayah ends in the count of Hafs}; .5 is somewhere inside"""
    out = {}
    for s, x in zip(ALL, SURAHS):
        marks = AYAT[str(book)]["ends"].get(str(s), {})
        out[s] = []
        for a in range(1, x[2] + 1):
            inner, end = marks.get(str(a), [[], 1])
            out[s] += [a - 1 + k for k in inner] + [a] * bool(end)
    return out


ENDS = {b: ends(b) for b in {r["book"] for r in RIW}}


def curl(rows, *more):
    """Many requests over few connections. rows: (url, file)"""
    config = folder / "curl.cfg"
    config.write_text("".join(f'url = "{u}"\noutput = "{f}"\n' for u, f in rows))
    return subprocess.run(["curl", "-sL", "--compressed", "--parallel", "--retry", "5", *more, "-K", config], capture_output=True, text=True, check=True).stdout


def lists(files):
    for name in NAMES:
        if name != "asbahani":
            for x in json.loads((folder / f"{name}.{files}.json").read_text())["data"]:
                yield (name if "صبهاني" not in x["name_ar"] else "asbahani"), x


def fetch():
    folder.mkdir(exist_ok=True)
    curl([(f"{API}?files={f}&timings=any&riwayah={n}", folder / f"{n}.{f}.json") for n in NAMES if n != "asbahani" for f in ("ayah", "surah")], "--parallel-max", "3")
    curl([(f"{API}/{x['id']}/surahs", folder / f"times{x['id']}.json") for _, x in lists("surah") if x["surahs"]], "--parallel-max", "3", "--rate", "200/m")
    with open(folder / "sizes.txt", "w") as out:
        for name, x in lists("ayah"):
            if name == "hafs":
                continue
            book = ENDS[RIW[NAMES.index(name)]["book"]]
            url = x["audio_url_template"].replace("{surah:3}", "%03d").replace("{ayah:3}", "%03d")
            for s, a, answer in re.findall(r"/(\d{3})(\d{3})\.mp3 (200 \d+|404)", curl([(url % (s, a), "/dev/null") for s in ALL for a in range(len(book[s]) + 3)],
                                           "-I", "--parallel-max", "40", "-w", "%{url_effective} %{http_code} %header{content-length}\n")):
                out.write(f"{x['id']} {int(s)} {int(a)} {answer}\n")


letters = collections.defaultdict(lambda: [0])
if step == "build":
    words = collections.Counter()
    for s, a, w in sqlite3.connect(f"file:{database}?mode=ro", uri=True).execute("select surahNo, ayahNo, wordText from word_statistics"):
        words[int(s), int(a)] += len(re.sub(r"[^\u0621-\u064a]", "", w))
    for s, x in zip(ALL, SURAHS):
        for a in range(1, x[2] + 1):
            letters[s].append(letters[s][-1] + words[s, a])


def lengths(book, s):
    at = [letters[s][int(v)] + (v % 1) * (letters[s][int(v) + 1] - letters[s][int(v)] if v % 1 else 0) for v in ENDS[book][s]]
    return [b - a for a, b in zip([0, *at], at)]


def fits(book, s, long):
    """How well the lengths of the ayat agree, from -1 to 1. long: {ayah: bytes or time}"""
    want = lengths(book, s)
    pairs = [(want[a - 1], n) for a, n in long.items() if a <= len(want)]
    if len(pairs) < 4:
        return 0
    x, y = (sum(p) / len(pairs) for p in zip(*pairs))
    spread = math.sqrt(sum((p - x) ** 2 for p, _ in pairs) * sum((q - y) ** 2 for _, q in pairs))
    return sum((p - x) * (q - y) for p, q in pairs) / spread if spread else 0


def way(usual, s, long):
    """The mushaf that divides surah s as the recording does: the usual one, unless another is clearly better."""
    top = max(long)
    known = usual if s != 1 else 10  # every recording by ayah starts with the basmalah as the first ayah
    if len(ENDS[known][s]) == top or 0 < top - len(ENDS[known][s]) and not any(len(ENDS[b][s]) == top for b in ENDS):
        best = max((round(fits(b, s, long), 2), b == known, -b) for b in ENDS if len(ENDS[b][s]) == top) if s != 1 else (0, 1, -10)
        return known if best[0] <= fits(known, s, long) + .05 else -best[2]
    if top < len(ENDS[known][s]):
        return known  # its last files are missing
    best = max((round(fits(b, s, long), 2), -b) for b in ENDS if len(ENDS[b][s]) == top)
    return -best[1] if best[0] > fits(known, s, long) else known


def build():
    size = collections.defaultdict(lambda: collections.defaultdict(dict))
    for line in open(folder / "sizes.txt"):
        i, s, a, code, n = (line + " 0").split()[:5]
        if code == "200":
            size[int(i)][int(s)][int(a)] = int(n)
    out, twin = [], set()
    share = {s: letters[s][-1] for s in ALL}
    linked = {x["id"]: x for _, x in lists("surah")}

    def row(name, x, files):
        note = x["name_ar"].split("من طريق")[1].strip() if "من طريق" in x["name_ar"] and name != "asbahani" else ""
        r = {"id": x["id"], "r": NAMES.index(name), "files": files, "ar": x["reciter_ar"], "en": x["reciter_en"] or x["reciter_ar"], "style": x["style"] or "murattal",
             "url": x["audio_url_template"].replace("{surah:3}", "{s}").replace("{ayah:3}", "{a}")}
        return r | ({"way": note} if note else {})

    for name, x in lists("ayah"):
        r, book = row(name, x, "ayah"), RIW[NAMES.index(name)]["book"]
        twin.add(x["surah_files_id"])
        if name == "hafs":
            rate = int((re.search(r"/(32|64|128)/", x["audio_url_template"]) or [0, 128])[1])
            t = folder / f"times{x['surah_files_id']}.json"
            spans = [s["duration_ms"] or 0 for s in json.loads(t.read_text())["data"]] if t.exists() else []
            r["mb"] = round(sum(spans) * rate / 8e6) if len(spans) == 114 and all(spans) else round(1700 * rate / 128)
        else:
            have = size[x["id"]]
            count, gone, bare = {}, {}, []
            for s in ALL:
                files = {a: n for a, n in have[s].items() if a}
                if not files:
                    continue
                b = way(book, s, files)
                if b != book:
                    count[s] = b
                if miss := [a for a in range(1, len(ENDS[b][s]) + 1) if a not in files]:
                    gone[s] = miss
                if s not in (1, 9) and 0 not in have[s]:
                    bare.append(s)
            r |= {"kb": [round(sum(have[s].values()) / 1000) for s in ALL], "count": count, "gone": gone, "bare": bare}
            if len(whole := [s for s in ALL if any(have[s].keys() - {0})]) < 114:
                r["only"] = whole
        out.append(r)
    for name, x in lists("surah"):
        if x["id"] in twin:
            continue
        r = row(name, x, "surah")
        # the times follow the count of the printed mushaf of that riwayah in the API, which is not always ours
        usual = {"qalun": 2, "duri_an_abu_amr": 1, "susi": 1}.get(name, RIW[r["r"]]["book"])
        every, still, count, spans = sorted(x["surahs"] + (x["surahs_audio_only"] or [])), list(x["surahs_audio_only"] or []), {}, 0
        if not every:
            continue  # a name without any recording
        if x["surahs"]:
            for t in json.loads((folder / f"times{x['id']}.json").read_text())["data"]:
                s, long = t["surah"], {}
                spans += t["duration_ms"] or 0
                for k in t["ayahs"]:
                    a = int(k["key"].split(":")[1])
                    long[a] = max(long.get(a, 0), k["end_ms"] - k["start_ms"])
                if not long:
                    still.append(s)
                    continue
                b = way(usual, s, long) if name != "hafs" else 10
                if s == 1 and name != "hafs":  # does the first ayah of the times hold the basmalah?
                    b = max((usual, 10), key=lambda q: fits(q, 1, long))
                if len(long) < len(ENDS[b][s]) - 2 or max(long) > len(ENDS[b][s]):
                    still.append(s)
                    continue
                if b != RIW[r["r"]]["book"]:
                    count[s] = b
        if len(every) < 114:
            r["only"] = every
        if not x["surahs"] or len(set(still)) == len(every):
            r["still"] = True
        elif still:
            r["still"] = sorted(set(still))
        part = sum(share[s] for s in every) / sum(share.values())
        r["mb"] = max(1, round(spans * 16 / 1e6)) if spans and len(x["surahs"]) == len(every) else round(1500 * part)
        out.append(r | {"count": count})
    for r in out:
        c = r.get("count") or {}
        usual, n = collections.Counter(c.values()).most_common(1)[0] if c else (0, 0)
        if n > 57:  # shorter the other way round
            own = RIW[r["r"]]["book"]
            c = {"all": usual} | {s: c.get(s, own) for s in ALL if c.get(s, own) != usual}
        r["count"] = c
        for k in ("count", "gone", "bare"):
            if not r.get(k):
                r.pop(k, None)
    # those we host ourselves, in shared/recitations
    out += json.loads((pathlib.Path(__file__).parent / "our_recitations.json").read_text())
    order = {"murattal": 0, "muallim": 1, "mujawwad": 2}
    out.sort(key=lambda r: (r["r"], r.get("still") is True, "only" in r, order[r["style"]], r["files"] != "ayah", r["ar"]))
    (here / "reciters.json").write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in out) + "\n]\n")
    for i, name in enumerate(NAMES):
        l = [r for r in out if r["r"] == i]
        print(f"{name:18}{len(l):4} recordings, {sum(r['files'] == 'ayah' for r in l):3} by ayah, {sum(r.get('still') is not True for r in l):4} can be followed")
    print(len(out), "in all")


{"fetch": fetch, "build": build}[step]()
