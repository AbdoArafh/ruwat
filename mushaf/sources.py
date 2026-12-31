"""Fetches the sources for checking the mushafs (stage 7) into a folder outside this repository.

python3 mushaf/sources.py FOLDER [name ...]

The books and printed mushafs belong to their authors and publishers. They are for consulting only:
never commit them, or their text, here. docs/sources.md says what each one is used for.
"""
import concurrent.futures, hashlib, html, json, pathlib, re, subprocess, sys, time, urllib.parse

ARCHIVE = {  # name: item on archive.org, its server, and which of its PDFs (all if left out)
    "hisham+dhakwan": ("pdfvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvquran", "ia800901"),
    "khalaf+khallad": ("mashaf-khalf-an-hamza-min-alshatibia", "ia903101"),
    "layth+duri": ("20200229_20200229_2359", "ia902805"),
    "rawh+ruways": ("pdvvvvvvvvvvvvvvvvvvfquran", "ia803100"),
    "bazzi+qunbul": ("20200228_20200228_2237", "ia802804"),
    "khalaf-ashir": ("quran-hafs-hamesh-khalaf", "ia800902"),
    "abu-jafar": ("pdcvvvvvvvvvvvvvvvvvfquran", "ia600708"),
    "asbahani": ("vvvvvvvvvvvvvvvvvvvvquran", "ia800902"),
    "tayyiba-mushaf": ("sa71mir_gmail_201603", "ia601908"),
    "budur": ("bodour.g", "ia600501"),
    "bayan": ("AdAlay", "ia801009"),
    "tiraz": ("alfirdwsiy2018_gmail_1175_201809", "ia802801"),
    "tabyin": ("motht", "ia601908"),
    "nashr": ("sa71mir_gmail_3_201808", "ia902809", 0),
}
SHAMELA = {"budur": 57, "bayan": 5542, "faraid": 8649, "tayyiba": 7795, "muqni": 10918, "dalil": 1484, "nashr": 22642, "tabyin": 29988}
COMPLEX = {  # the King Fahd Complex texts, with the hashes printed on their page
    "hafs-3.0": "6d4b6b2b6a290bda1d8e3179bc6aab7d49f6faedd3f2d31f7d589d5e6e99f8f4",
    "warsh-3.0": "b2436cc201cddd3e456aba708b0a2e5b851ce6c5a3405db932fd07db612f8650",
    "qalun-3.0": "e690c51bb522f2eae2eb01bea4e386b9ea247f950ffa6cf59666beba4d5ce23a",
    "shubah-3.0": "571095dda511a7de359d782974e7c0f466f66cd455619108c8a1742b2c9493d5",
    "duri-2.0": "84e5569790f96b05896b8f44ebe8d82d98377a929ac0e87dd8af4dbec52cb0c1",
    "susi-3.0": "dd0c0b773c6baf8184c27043002ab8660609bda47dbf9983168741bda6806ef3",
    "bazzi-3.0": "9ccb44b0ff30ccfb5b098c3718ea230453d1f11457808c3ff04395796fdad301",
}


def curl(url, out=None):
    more = ["-C", "-", "-o", str(out)] if out else []
    return subprocess.run(["curl", "-sfL", "--retry", "4", "--retry-all-errors", *more, url], capture_output=True).stdout


def digest(path, kind):
    return hashlib.new(kind, path.read_bytes()).hexdigest() if path.exists() else ""


def scan(name, to):
    item, server, *which = ARCHIVE[name]
    about = json.loads(curl(f"https://archive.org/metadata/{item}"))
    files = [f for f in about["files"] if f["source"] == "original" and f["name"].lower().endswith(".pdf")]
    files, good = files[which[0]:which[0] + 1] if which else files, True
    for n, f in enumerate(files):
        out = to / f"{name}{f'-{n}' if len(files) > 1 else ''}.pdf"
        if digest(out, "md5") != f["md5"]:
            curl(f"https://{server}.us.archive.org{about['dir']}/{urllib.parse.quote(f['name'])}", out)
        good &= digest(out, "md5") == f["md5"]
    return good


def text(name, to):
    book, out = SHAMELA[name], to / f"{name}.jsonl"
    page = lambda n: curl(f"https://shamela.ws/book/{book}/{n}").decode()
    last = max(map(int, re.findall(rf"book/{book}/(\d+)", page(1))))

    def one(n):
        p = page(n)
        time.sleep(.25)
        title, body = re.search(r"<title>(.*?) - كتاب", p, re.S), re.search(r'<div class="nass[^"]*"[^>]*>(.*?)<div class="(?:reader-bottom|pager)', p, re.S)
        clean = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<(br|/p|/div)[^>]*>", "\n", body[1]))).strip() if body else ""
        return {"n": n, "t": title and title[1], "x": clean}

    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        pages = list(pool.map(one, range(1, last + 1)))
    out.write_text("".join(json.dumps(p, ensure_ascii=False) + "\n" for p in pages))
    return all(p["x"] for p in pages)


def complex_(name, to):
    out = to / f"{name}.zip"
    if digest(out, "sha256") != COMPLEX[name]:
        curl(f"https://qurancomplex.gov.sa/files/quran-data-{name}.zip", out)
    return digest(out, "sha256") == COMPLEX[name]


if __name__ == "__main__":
    root, only = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2:]
    assert pathlib.Path(__file__).resolve().parents[1] not in [root, *root.parents], "choose a folder outside this repository"
    jobs = [(get, kind, name) for get, kind, names in ((complex_, "complex", COMPLEX), (text, "shamela", SHAMELA), (scan, "scans", ARCHIVE)) for name in names if not only or name in only]
    for _, kind, _ in jobs:
        (root / kind).mkdir(parents=True, exist_ok=True)
    for get, kind, name in jobs:
        print("ok " if get(name, root / kind) else "BAD", kind, name, flush=True)
