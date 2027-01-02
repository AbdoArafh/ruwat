"""Builds the website: python3 apps/web/build.py OUT

Everything comes from this repository, and Python needs nothing installed.
OUT must not exist yet. It becomes the folder to put online.
"""
import hashlib, json, pathlib, re, shutil, struct, sys, zlib

web = pathlib.Path(__file__).resolve().parent
shared = web.parent.parent / "shared"
out = pathlib.Path(sys.argv[1])
assert not out.exists(), f"{out} already exists; choose a new folder"
out.mkdir(parents=True)

# The mushaf: shapes, then 8 page numbers per file, each with that page of every book.
# Each file is named after its own content, so after a change a phone downloads only the files that changed.
# The names go into the app, so shapes and pages of two builds can never mix.
raw = (shared / "mushaf.bin").read_bytes()
assert raw[:4] == b"TQM1"
books, pages = struct.unpack_from("<HH", raw, 4)
offsets = struct.unpack_from(f"<{pages + 2}I", raw, 8 + books)
block = lambda i: raw[offsets[i]:offsets[i + 1]]
# A file of blocks: how many, the length of each (32 bits, little-endian), then the blocks.
pack = lambda blocks: struct.pack(f"<{len(blocks) + 1}I", len(blocks), *map(len, blocks)) + b"".join(blocks)
(out / "mushaf/p").mkdir(parents=True)
names = []


def part(name, blocks):
    body = pack(blocks)
    names.append(f"mushaf/{name}-{hashlib.sha256(body).hexdigest()[:10]}.bin")
    (out / names[-1]).write_bytes(body)


part("shapes", [block(0)])
for c in range(0, pages, 8):
    part(f"p/{c // 8}", [block(p + 1) for p in range(c, min(pages, c + 8))])

# Our own mushaf: also 8 pages in a file, but only for readers who choose it in the settings.
raw2 = (shared / "ours.bin").read_bytes()
assert raw2[:4] == b"TQM3"
count, = struct.unpack_from("<H", raw2, 4)
ends = list(raw2[6:6 + count])  # how many ayat end on each page
offsets2 = struct.unpack_from(f"<{count + 3}I", raw2, 6 + count)  # first the trees that pen.js reads with and the repeated shapes, then the pages
(out / "ours/p").mkdir(parents=True)
ours = []
for c in range(0, count, 8):
    body = pack([raw2[offsets2[p + 2]:offsets2[p + 3]] for p in range(c, min(count, c + 8))])
    ours.append(f"ours/p/{c // 8}-{hashlib.sha256(body).hexdigest()[:10]}.bin")
    (out / ours[-1]).write_bytes(body)
body = pack([raw2[offsets2[0]:offsets2[1]], raw2[offsets2[1]:offsets2[2]]])
trees = f"ours/trees-{hashlib.sha256(body).hexdigest()[:10]}.bin"
(out / trees).write_bytes(body)
body = (web / "pen.js").read_bytes()
pen = f"ours/pen-{hashlib.sha256(body).hexdigest()[:10]}.js"
(out / pen).write_bytes(body)

# Where every ayah ends, made by mushaf/ayat.py for exactly this mushaf file.
ayat = json.loads((shared / "ayat.json").read_text())
assert hashlib.sha256(raw).hexdigest()[:10] == ayat["mushaf"], "shared/ayat.json belongs to another mushaf file; run mushaf/ayat.py"
shutil.copy(shared / "ayat.json", out / "ayat.json")

# Search index, made by mushaf/search_index.py.
(out / "search.bin").write_bytes(pack([zlib.compress((shared / "search.json").read_bytes(), 9)]))

# Which word of every mushaf is which word of Hafs, made by mushaf/words.py.
(out / "words.bin").write_bytes(pack([zlib.compress((shared / "words.json").read_bytes(), 9)]))

# Surah list: Arabic name, English name, ayat, page. The last row holds the first page of each juz.
rows = json.loads((shared / "surahs.json").read_text())
assert len(rows) == 115 and len(rows[114]) == 30
shutil.copy(shared / "surahs.json", out / "index.json")

# Tafsir and translations, made by mushaf/texts.py. They stay out of the offline list below:
# read.js downloads only what the reader chooses, and checks it against the fingerprints in texts.json.
shutil.copy(shared / "texts.json", out / "texts.json")
texts = json.loads((shared / "texts.json").read_text())

# Which printed page of the qiraat book has which ayah, made by mushaf/qiraat_book.js. The book itself is read live.
shutil.copy(shared / "qiraat_book.json", out / "qiraat_book.json")

# The recordings of every riwayah, made by mushaf/reciters.py. The sound itself comes from where it is published.
shutil.copy(shared / "reciters.json", out / "reciters.json")

# The names font goes out exactly as it came: its licence does not allow changing it.
for f in ["names.ttf", "titles.woff2"]:
    shutil.copy(shared / f, out / f)

# The app, with the shared names and texts put in.
app = (web / "app.js").read_text()
assert app.count("/*search.js*/") == 1
app = app.replace("/*deco.js*/", (web / "deco.js").read_text()).replace("/*search.js*/", (web / "search.js").read_text()).replace("/*words.js*/", (web / "words.js").read_text()).replace("/*read.js*/", (web / "read.js").read_text()).replace("/*book.js*/", (web / "book.js").read_text()).replace("/*listen.js*/", (web / "listen.js").read_text()).replace("/*daily.js*/", (web / "daily.js").read_text())
assert app.count("/*mushaf*/[]") == 1
app = app.replace("/*mushaf*/[]", json.dumps(names, separators=(",", ":")))
assert app.count("/*ours*/[[],[],'','']") == 1
app = app.replace("/*ours*/[[],[],'','']", json.dumps([ours, ends, trees, pen], separators=(",", ":")))
# All parts share one scope, and a second function with the same name would quietly replace the first.
named = re.findall(r"(?:^|[;}])\s*(?:async )?function\*? (\w+)\(", app, re.M)
assert len(named) == len(set(named)), f"used twice: {sorted(n for n in set(named) if named.count(n) > 1)}"
for name in ["strings", "riwayat"]:
    mark = f"/*shared:{name}*/"
    assert app.count(mark) == 1
    app = app.replace(mark, json.dumps(json.loads((shared / f"{name}.json").read_text()), ensure_ascii=False, separators=(",", ":")))
assert app.count("/*shared:logo*/") == 1
app = app.replace("/*shared:logo*/", json.dumps((shared / "logo-one-colour.svg").read_text().strip()))
(out / "app.js").write_text(app)
for f in ["index.html", "manifest.webmanifest", "licences.txt", "ui.woff2", "brackets.woff2", "icon-192.png", "icon-512.png", "icon-full-512.png"]:
    shutil.copy(web / f, out / f)

# The offline list: every file with its fingerprint and size.
files = {}
for f in sorted(p for p in out.rglob("*") if p.is_file()):
    body = f.read_bytes()
    files[f.relative_to(out).as_posix()] = [hashlib.sha256(body).hexdigest()[:32], len(body)]
worker = (web / "sw.js").read_text()
assert worker.count("{}/*FILES*/") == 1
(out / "sw.js").write_text(worker.replace("{}/*FILES*/", json.dumps(files, separators=(",", ":"))))
shutil.copy(web / "_headers", out / "_headers")
# Recitations that are nowhere else to be found. Also outside the offline list: listen.js keeps the chosen ones.
shutil.copytree(shared / "recitations", out / "recitations")
for b in texts:
    shutil.copytree(shared / "texts" / b["id"], out / "texts" / f"{b['id']}-{b['key']}")
print(f"{len(files)} files, {sum(s for _, s in files.values()) / 1e6:.1f} MB in {out}")
