#!/usr/bin/env python3
"""Write docs/pdf-mistakes.md, the list of every mistake found in the PDF mushafs, from the correction lists.

    python3 mushaf/mistakes.py

Run it again whenever marks.json, ayah_numbers.json, letters.json or letters_proposed.json changes.
"""
import json, pathlib

root = pathlib.Path(__file__).parent.parent
read = lambda p: json.loads((root / p).read_text(encoding="utf-8"))
riwayat, surahs, search = read("shared/riwayat.json"), read("shared/surahs.json"), read("shared/search.json")["ayat"]
marks, numbers, letters = read("mushaf/marks.json"), read("mushaf/ayah_numbers.json")["wrong"], read("mushaf/letters.json") + read("mushaf/letters_proposed.json")
# marks moved only to look like the other mushafs are not mistakes: they are listed apart and not counted
moved, letters = [x for x in letters if x.get("placement")], [x for x in letters if not x.get("placement")]
# two narrators can share one PDF
books = {}
for r in riwayat:
    books.setdefault(r["book"], []).append(r)
title = {b: " and ".join(r["en"] for r in l) + (f" (from {l[0]['enFrom']})" if sum(l[0]["en"] == o["en"] for o in riwayat) > 1 else "") for b, l in books.items()}
arabic = {b: " و".join(r["ar"] for r in l) for b, l in books.items()}
anchor = lambda b: "".join(c for c in f"{title[b]} {b}".lower().replace(" ", "-") if c.isalnum() or c == "-")


def word(place):
    """The plain spelling of a word of Hafs, from the search text: only to find the word."""
    s, a, w = map(int, place.split(":"))
    return search[s - 1][a - 1].split()[w - 1].split("/")[0]


KIND = {"move": "Mark in the wrong place", "remove": "Extra mark", "replace": "Wrong mark", "ayah_end": "Ayah ends in the wrong place",
        "places": "Ayah number in the wrong place", "swap": "Ayah number in the wrong place", "words": "Damaged word", "add": "Missing mark"}
early = [(kind, m) for kind, l in marks.items() for m in l]
printed = [(w["surah"], w["ayah"], w["printed"], *at) for w in numbers for at in w["at"]]
total = len(early) + len(printed) + len(letters)

waiting = sum("approved" not in x for x in letters)
waiting = f"| Marks and letters found in stages 7 and 7.5 | {waiting} | **not yet**, waiting for the owner's approval | `mushaf/letters_proposed.json` |\n" if waiting else ""

out = [f"""# Mistakes in the PDF mushafs

The twenty mushafs come from the PDFs of Islamweb. This is every mistake we have found in them: {total:,} places. Made by `mushaf/mistakes.py` from the lists the converter uses, so please don't edit it by hand.

| Kind | Places | In the app | List |
|---|---|---|---|
| Misprinted ayah numbers | {len(printed)} | corrected | `mushaf/ayah_numbers.json` |
| Marks, words and ayah ends found first | {len(early)} | corrected | `mushaf/marks.json` |
| Marks and letters found in stages 7 and 7.5 | {sum("approved" in x for x in letters)} | corrected | `mushaf/letters.json` |
{waiting}
## How to read the lists

- **Page and line** are those of the PDF. A line is counted from the top, without surah headings.
- **Ayah** is the number in that mushaf. Where Hafs has another number, it follows in brackets.
- **Word** is its place in the ayah of Hafs, with its plain spelling, only to help find it.
- **Tanween** is written in two ways: *stacked*, where the noon is pronounced clearly, and *staggered*, where it is merged or hidden.
- **Imala dot** is a filled dot under the letter, and the **taqlil circle** is an open one.
- **Source** is what the word was checked with: the published text of the King Fahd Complex, a page of a [printed mushaf](sources.md), or one of the [books of qiraat](sources.md). They were made apart from these PDFs.

## Mistakes by mushaf

| Mushaf | Ayah numbers | Found first | Stages 7 and 7.5 | All |
|---|---|---|---|---|"""]
for b in books:
    n = sum(p[3] == b for p in printed), sum(m["book"] == b for _, m in early), sum(l["book"] == b for l in letters)
    out.append(f"| [{title[b]}, {arabic[b]}](#{anchor(b)}) | {n[0]} | {n[1]} | {n[2]} | {sum(n)} |" if sum(n) else f"| {title[b]}, {arabic[b]} | 0 | 0 | 0 | 0 |")
for b, l in books.items():
    r = l[0]
    a, e, l = [p for p in printed if p[3] == b], [(k, m) for k, m in early if m["book"] == b], [x for x in letters if x["book"] == b]
    if not a and not e and not l:
        continue
    out.append(f"\n## {title[b]} {b}\n\n{arabic[b]} عن {r['arFrom']}")
    if a:
        out.append("\n**Misprinted ayah numbers, corrected**\n\n| Page | Surah | Printed | Right |\n|---|---|---|---|")
        out += [f"| {p} | {s} {surahs[s - 1][0]} | {wrong} | {right} |" for s, right, wrong, _, p, *_ in sorted(a, key=lambda x: (x[4], x[0], x[1]))]
    if e:
        out.append("\n**Found first, corrected**\n\n| Page | Kind | What | Why |\n|---|---|---|---|")
        out += [f"| {m['page']} | {KIND[k]} | {m['what']} | {m['why']} |" for k, m in sorted(e, key=lambda x: x[1]["page"])]
    for l, state in ([x for x in l if "approved" in x], "corrected"), ([x for x in l if "approved" not in x], "waiting for approval"):
        if not l:
            continue
        out.append(f"\n**Found in stages 7 and 7.5, {state}**\n\n| Page | Line | Ayah | Word | Mistake | Source |\n|---|---|---|---|---|---|")
        for x in sorted(l, key=lambda x: (x["page"], x["line"], list(map(int, x["word"].split(":"))))):
            s, h, w = x["word"].split(":")
            out.append(f"| {x['page']} | {x['line']} | {s}:{x['ayah']}{'' if int(h) == x['ayah'] else f' (Hafs {h})'} | {w} {word(x['word'])} | {x['what']} | {x['source']} |")
out.append("""
## Not mistakes: marks moved to match

The PDF is right here. The owner asked for the mark to stand where the other mushafs have it.

| Mushaf | Page | Line | Ayah | Change |
|---|---|---|---|---|""")
out += [f"| {title[x['book']]} | {x['page']} | {x['line']} | {x['word'].split(':')[0]}:{x['ayah']} | {x['what']} |" for x in moved]
out.append("""
## Looked at and left as printed

These looked wrong to a script. Each was drawn and looked at, and was found right, so nothing changes:

- Hafs 33:66, word 11. Khalaf and Ruways 76:15, word 8. Qalun 27:87, word 17. Al-Asbahani 18:57.
- Tanween in 2:163, 5:115, 9:106, 12:53 and 53:50.
- Abu al-Harith and al-Duri from al-Kisai 7:26: the fatha is in its place on the page. The file only stores it with the next word.
- Ibn Dhakwan 3:184, word 10, and 57:26, word 4: the fatha of the waw is printed, as a rare shape. The first was found by the owner.
- Khalaf 2:100: the word that seemed missing is at the end of the line before.

## Oddities in the files

These are not mistakes a reader can see, but they matter to anyone who works with the PDFs:

- Ibn Dhakwan, page 525: two versions of the same letters are embedded under one font name. The converter keeps them apart.
- Some words are drawn touching the next word or the ayah number, 48 of them so closely that they cannot be told apart. The app leaves these without a match.
""")
(root / "docs/pdf-mistakes.md").write_text("\n".join(out), encoding="utf-8")
print(total, "places written")
