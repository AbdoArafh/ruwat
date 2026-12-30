"""Builds the website: python3 apps/web/build.py INPUTS OUT

INPUTS holds three files that are not in this repository (see README.md):
  mushaf.bin   made by mushaf/convert.py
  hafs.json    surah names, and where each surah, juz and page starts
  names.ttf    the King Fahd Complex font Uthmanic Hafs
OUT must not exist yet. It becomes the folder to put online.
"""
import base64, bisect, hashlib, json, pathlib, shutil, struct, sys
from fontTools import subset

web = pathlib.Path(__file__).resolve().parent
shared = web.parent.parent / "shared"
inputs, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
assert not out.exists(), f"{out} already exists; choose a new folder"
out.mkdir(parents=True)

# The mushaf: shapes, then 8 page numbers per file, each with that page of every book.
# The folder is named after the content, so shapes and pages of two builds can never mix.
raw = (inputs / "mushaf.bin").read_bytes()
assert raw[:4] == b"TQM1"
books, pages = struct.unpack_from("<HH", raw, 4)
offsets = struct.unpack_from(f"<{pages + 2}I", raw, 8 + books)
block = lambda i: base64.b64encode(raw[offsets[i]:offsets[i + 1]]).decode()
data = "mushaf-" + hashlib.sha256(raw).hexdigest()[:10]
(out / data / "p").mkdir(parents=True)
(out / data / "shapes.json").write_text(json.dumps([block(0)]))
for c in range(0, pages, 8):
    (out / data / "p" / f"{c // 8}.json").write_text(json.dumps([block(p + 1) for p in range(c, min(pages, c + 8))]))

# Where every ayah ends, made by mushaf/ayat.py for exactly this mushaf file.
ayat = json.loads((shared / "ayat.json").read_text())
assert data == "mushaf-" + ayat["mushaf"], "shared/ayat.json belongs to another mushaf file; run mushaf/ayat.py"
shutil.copy(shared / "ayat.json", out / "ayat.json")

# Surah list: Arabic name, English name, ayat, page. The last row holds the first page of each juz.
hafs = json.loads((inputs / "hafs.json").read_text())
page_of = lambda position: bisect.bisect_right(hafs["page_starts"], position)
rows = [[s["name_ar"], s["name_en"], s["ayah_count"], page_of(p)] for s, p in zip(hafs["surahs"], hafs["surah_starts"])]
assert len(rows) == 114 and len(hafs["juz_starts"]) == 30
(out / "index.json").write_text(json.dumps(rows + [[page_of(p) for p in hafs["juz_starts"]]], ensure_ascii=False))

# Names font: only the letters, marks and digits the interface needs.
options = subset.Options()
options.layout_features, options.flavor = ["*"], "woff2"
font = subset.load_font(str(inputs / "names.ttf"), options)
cut = subset.Subsetter(options)
cut.populate(unicodes=[0x20, *range(0x621, 0x653), *range(0x660, 0x66A), 0x670, 0x671, 0x6DD])
cut.subset(font)
subset.save_font(font, str(out / "names.woff2"), options)

# The app, with the shared names and texts put in.
app = (web / "app.js").read_text().replace("MUSHAF/", data + "/")
for name in ["strings", "riwayat"]:
    mark = f"/*shared:{name}*/"
    assert app.count(mark) == 1
    app = app.replace(mark, json.dumps(json.loads((shared / f"{name}.json").read_text()), ensure_ascii=False, separators=(",", ":")))
assert app.count("/*shared:logo*/") == 1
app = app.replace("/*shared:logo*/", json.dumps((shared / "logo-one-colour.svg").read_text().strip()))
(out / "app.js").write_text(app)
for f in ["index.html", "manifest.webmanifest", "licences.txt", "ui.woff2", "icon-192.png", "icon-512.png", "icon-full-512.png"]:
    shutil.copy(web / f, out / f)

# The offline list: every file with its fingerprint and size.
files = {}
for f in sorted(p for p in out.rglob("*") if p.is_file()):
    body = f.read_bytes()
    files[f.relative_to(out).as_posix()] = [hashlib.sha256(body).hexdigest()[:32], len(body)]
worker = (web / "sw.js").read_text()
assert worker.count("{}/*FILES*/") == 1
(out / "sw.js").write_text(worker.replace("{}/*FILES*/", json.dumps(files, separators=(",", ":"))))
for f in ["_headers", "vercel.json"]:  # settings for the host, not part of the offline list
    shutil.copy(web / f, out / f)
print(f"{len(files)} files, {sum(s for _, s in files.values()) / 1e6:.1f} MB in {out}")
