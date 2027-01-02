# Mushaf file format, version 1

One file holds every mushaf. All numbers are little-endian. `varint` is 7 bits per byte, lowest first, with the high bit meaning "more". `signed` is a zigzag varint.

    "TQM1", u16 book count, u16 page count, u8 book number for each book
    u32 offsets[page count + 2]     start of each block, then the end of the file
    block 0                         shapes and styles
    block 1..604                    one per page number, holding that page of every book

Each block is zlib data and can be read alone.

**Block 0:** varint shape count, then for each shape: varint units per em, signed usual advance (1/1000 em), varint operation count, one letter per operation (`M L Q C Z`), then signed coordinate differences. Coordinates are doubled, y points up. Then varint style count, and for each style: varint size (1/100 pt), varint outline width (1/100 pt, 0 means filled), three bytes red, green, blue.

The number of every shape and style is fixed in `numbers.json`. `convert.py` reads it and adds new ones at the end, so a correction changes only its own page, and people download only that page again.

**Page block:** five kinds of data, each stored for every book in turn. First come 5 × book count varint lengths, then the data:

1. varint page width, height, crop box (left, top, right, bottom), letter count. Unit: 1/50 pt
2. u16 shape number for each letter
3. signed x difference from the predicted position
4. signed y difference from the previous letter
5. runs: varint letter count, varint style number

The predicted x is `previous x + floor((advance × size × 50 + 50000) / 100000)`, using the previous letter's advance and size, starting from 0. Letters are in drawing order. Draw nothing outside the crop box.

## Our own mushaf

`shared/ours.bin` holds the pages written in our own hand, in Hafs for now. All numbers are little-endian.

    "TQM3", u16 page count, u8 ayat ending on each page
    u32 offsets[page count + 3]
    the trees, one zlib block
    the repeated shapes, one block like a page with a piece for each shape
    the pages, one block each

`apps/web/pen.js` reads it and `pen_pack.js` writes it. Nothing is rounded: the same numbers come back. An outline that stands in many places exactly alike, with its holes, is kept once among the repeated shapes, and a page gives its number and place. Each number is stored as its distance from a guess, with the chances that a decision tree gives for it, in range coding (rANS: 12-bit chances, a state of 31 bits, 16 bits at a time). `pen_tree.c` grows the trees from a quarter of our own pages, and the chances are counted on all of them. In the trees, each place is a varint question + 1 and a signed limit, or 0 and the chances: how many, then for each class the gap to the one before and the chance - 1, out of 4096.

The same pages as plain numbers are made by `node mushaf/pen_pack.js --open shared/ours.bin PLAIN.bin`:

    "TQM2", u16 page count, u8 ayat ending on each page
    u32 offsets[page count + 1]
    one zlib block per page

One unit is a hundredth of the unit the letters are measured in, and y points down. Each plain page holds:

1. varint line count, then for each line: signed y of the line the letters stand on, varint 1 for a basmala above a surah
2. varint frame count, then for each surah name: left, top, right, bottom, signed
3. the page box: left, top, right, bottom, signed
4. varint count of pieces, then for each: one letter for its kind (`w` word, `b` basmala, `p` pause sign, `n` ayah number, `s` star of a quarter, `j` sajda sign, `l` sajda line), varint line, signed x, varint width, varint operation count
5. varint length of the x part
6. the operations of all pieces (`M L C Z`), then all x differences, then all y differences, signed. Here one step is four units and y points up, from the left of the piece and its line

The light pen is stored. The medium pen is drawn from it: the same outline with a line of 0.13 letter units around it.

## Book numbers

These follow the source files, checked against the label inside each PDF. Qalun has no label and was identified by being the only one left.

| | | | |
|---|---|---|---|
| 1 Qalun | 2 Warsh | 3 al-Bazzi | 4 Qunbul |
| 5 al-Duri (Abu Amr) | 6 al-Susi | 7 Hisham | 8 Ibn Dhakwan |
| 9 Shubah | 10 Hafs | 11 Khalaf (Hamzah) | 12 Khallad |
| 13 Abu al-Harith | 14 al-Duri (al-Kisai) | 15 Ibn Wardan | 16 Ibn Jammaz |
| 17 Ruways | 18 Rawh | 19 Idris, also used for Ishaq | 21 al-Asbahani |

## Corrected ayah numbers

`ayah_numbers.json` lists every misprinted number with its place. `ayah_numbers.py` replaces only the digits, copied from a right number in the same mushaf, and stops if anything is not as listed. The 72 pages this changes will show up as different in `verify.py`, inside the ayah marker only. Each correction was checked against the ayat before and after it, and against the published [ayah counts](https://github.com/quran-ws/qiraat-ayah-map); 96 were also compared with King Fahd Complex mushafs.

## Marks put back, dots removed

`marks.json` lists every mark that the PDFs print away from its word, with both places, the reason and who approved it. `marks.py` moves exactly those and stops if anything is not as listed. There are two: the kasra of صراط in 42:53, on page 489 of Shubah, and the sukun of «لهم» in 2:114, on page 18 of Rawh.

It also lists five stray dots that belong to no letter. The PDFs use that shape nowhere else, and it is left out.

Two more corrections are listed there: a kasra for a misprinted fatha in 33:17 of Hafs and of Ruways (page 420), and an ayah marker of al-Susi, surah 8 (page 182). Moving the marker moves the words after it to the places they have in al-Duri. `verify.py` shows these three pages as different.

`places` and `swap` put three ayah numbers back before the word they were printed after (Qunbul page 75, Ruways 122, Khallad 575). `words` puts in the «من» missing from 2:200 in Ibn Wardan and Ibn Jammaz (page 31): it and the next word are copied from 2:8 of the same mushaf. `verify.py` shows these five pages as different too.

In «شاء», `remove` takes out a fatha printed over the imala dot in Khalaf 6:35 and Khallad 25:10, 25:45 and 25:57, and `words` copies the word of 80:22 to 80:12 in Ibn Dhakwan, with its colour. That is five more pages.

## Ayah ends

`ayat.py` makes `shared/ayat.json`: how many ayat end on each page of each mushaf, and how each riwayah's ayah ends differ from Hafs. It stops if the printed numbers do not run 1, 2, 3... in every surah, or if the letters before the markers do not match Hafs. Run it again whenever the mushaf file changes.

`search_index.py` makes `shared/search.json`, the bare letters that search looks through, from the King Fahd Complex texts as published by [quran-text](https://github.com/quran-ws/quran-text). They are only for finding an ayah and are never shown. Texts exist for Hafs, Shubah, Al-Duri from Abu Amr, Al-Susi, Al-Bazzi, Qalun and Warsh.

The published places come from [qiraat-ayah-map](https://github.com/quran-ws/qiraat-ayah-map). Six riwayat differ from it in one or two surahs; the printed mushafs are followed there:

| Riwayah | Surah | Printed | Published |
|---|---|---|---|
| Warsh, al-Asbahani | 67 | 30 | 31 |
| al-Bazzi, Qunbul | 78 | 41 | 40 |
| al-Bazzi, Qunbul | 91 | 16 | 15 |
| al-Duri (Abu Amr) | 38 | 86 | 85 |
| Rawh | 84 | 25 | 23 |

## Use

`PDF_FOLDER` holds the Islamweb PDFs, named `book1.pdf` to `book21.pdf` by the numbers above. There is no `book20`, because Ishaq and Idris share one.

    pip install pymupdf fonttools numpy opencv-python-headless
    python3 convert.py PDF_FOLDER mushaf.bin    # about 2 minutes
    python3 verify.py PDF_FOLDER mushaf.bin     # every page, about 10 minutes

`words_dump.js` and `words.py` make `shared/words.json`, which says which word of each mushaf is which word in Hafs, and which mushafs draw it alike. Run them again whenever the pages, `ayat.json` or the way the app finds words changes. `alike.json` lists shapes that look the same under different numbers. The start of `words.py` explains how to run them and what the file holds.

## Pages of the qiraat book

`qiraat_book.js` makes `shared/qiraat_book.json`: for each surah, `[first ayah, last ayah, volume, page, how many pages, ...]` for each heading in the qiraat section of Al-Mawsuah al-Quraniyyah. Numbers only, none of its text. The app asks the [Quranpedia API](https://api.quranpedia.net/api-docs) for those pages when the reader opens the book.

`letters.json` lists the corrections of marks and letters found in stage 7 and approved by the owner; `marks.py` applies them and stops if a page is not as listed. `letters_proposed.json` lists those that wait for approval, and nothing applies them. Both have the same form: each has the book, the page, the line (`y`), the word in Hafs numbering (`surah:ayah:word`), the shapes to take out (`out`) and to put in (`put`) as `[number in numbers.json, x, colour if not black]`, the source it was checked with, the ayah number in that mushaf, the line on the page, and the mistake in words. `room` is for a missing letter that needs space: how wide it is, the letter it follows, and the first letter after each space of the line, which gives its share. The width is negative when a letter is taken out. `bottom` is where the page now ends, when the PDF cuts it above the missing mark. `mistakes.py` writes `docs/pdf-mistakes.md` from them and from the other two lists.
