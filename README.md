<img src="shared/logo.svg" width="180" alt="Ruwat logo">

# رواة · Ruwat

مصحف مجاني بالقراءات العشر، يعمل دون إنترنت، بلا إعلانات ولا حسابات.

A free, offline mushaf for the ten qiraat, with no ads and no accounts. *Ruwat* means "the narrators". Hold the mushaf button and slide through their names: the page changes at once, and you stay on the same page.

| Folder | What it holds |
|---|---|
| [`apps/web`](apps/web/README.md) | The web app. Installs to the home screen and works offline |
| [`apps/android`](apps/android/README.md) | The Android app. Not started yet |
| [`shared`](shared) | Used by both apps: where every ayah ends, the mushaf file, the surah list, the names font, names of the riwayat, the tafsirs and translations, all interface text in Arabic and English, and the logo |
| [`mushaf`](mushaf/FORMAT.md) | Turns the PDF mushafs into one small file, and checks every page against the originals |
| [`docs`](docs/plan.md) | The plan, and [the journey](docs/journey.md): what we tried, what went wrong and why we chose what we chose |

**Status:** early. The web app works in a desktop test browser, and still needs testing on real phones.

## The mushaf pages

The pages are those published by [Islamweb](https://www.islamweb.net), Ministry of Awqaf and Islamic Affairs, Qatar. The converted file is [`shared/mushaf.bin`](shared/mushaf.bin). The pages are not ours to license, and neither is the King Fahd Complex font used for surah and riwayah names.

20 PDFs of about 95 MB become one file of 9.2 MB. The letters are never typed or redrawn: their outlines are copied from the PDFs. Every one of the 12,080 pages was drawn again and compared with its PDF. Nine still differ slightly: one lacks a decorative line at the bottom edge, and the rest differ by a few pixels.

The PDFs have some misprinted ayah numbers, such as 1390 for 139. The converter corrects 190 of them, all listed in [`mushaf/ayah_numbers.json`](mushaf/ayah_numbers.json). Every mistake found in the PDFs is described in [this list](docs/pdf-mistakes.md). It also corrects a few other misprints, such as a missing word, a stray dot or an ayah number one word late, each listed in [`mushaf/marks.json`](mushaf/marks.json). Nothing else in the file is changed.

**Our own mushaf** is a second choice in settings, a trial in Hafs for now. Its 604 pages are in [`shared/ours.bin`](shared/ours.bin). They were written for this app with our own pen, based on the handwriting of the calligrapher Uthman Taha in the first Madinah mushaf of the King Fahd Complex, and the words stand where they stand there. It is not issued or approved by the Complex.

On screens with room to spare, the app draws the letters up to 10% taller and slightly heavier, and opens the lines, for easier reading. Every letter stays in its line and place. The optional decorations and surah headings are ours, drawn around the text. They are not part of the published pages.

Found a mistake in a page? Please open an issue with the riwayah and the page number.

## Tafsir and translations

Six tafsirs in Arabic and one in English come from the [Tafsir Center for Quranic Studies](https://huggingface.co/datasets/tafsircenter/tafsir-mcp-data), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Three English translations come from [QuranEnc.com](https://quranenc.com), with their version numbers. [`mushaf/texts.py`](mushaf/texts.py) cuts them into small files and changes no word: it only takes out web page codes and empty lines, and marks the footnotes. The ends of four passages of Al-Baghawi, cut off in that database, come from [tafsir_api](https://github.com/spa5k/tafsir_api). The meaning, grammar and qiraat notes of each word are from the Tafsir Center too. Found a mistake in a translation? Please report it to QuranEnc.com too.

## Recitations

The recitations are listed by the [Quranpedia API](https://api.quranpedia.net/api-docs) and played from its site and from [mp3quran.net](https://mp3quran.net). One is in this repository: Ash-Shu'ara and the opening of An-Naml by Sheikh Abdul Fattah Al-Marsafi, found nowhere else but on [YouTube](https://www.youtube.com/watch?v=1BDmqJCn0Ro). Its ayah times were made with [quran-fastconformer-ctc-ar](https://huggingface.co/mrmuminov/quran-fastconformer-ctc-ar) (CC BY 4.0). [`mushaf/reciters.py`](mushaf/reciters.py) makes the list, checks how each recording counts the ayat, and notes the few missing ones.

## Licence

The code is under [GPL-3.0](LICENSE): use it, change it and share it, but versions you release must stay open too. The bundled font and icons keep their own licences, listed in [`licences.txt`](apps/web/licences.txt). The mushaf pages and the King Fahd Complex font are not covered.
