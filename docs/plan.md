# Plan

## Principles

1. **The text is untouchable.** It comes from a named source and is never edited or generated.
2. **Offline first.** Reading never needs the internet.
3. **Your place is never lost.**
4. **No ads, tracking or accounts.**
5. **Honest about gaps.** What is missing or unreviewed is said openly.

## Stages

Each stage is built and tested in the web app first. The Android app then follows with the finished design.

1. **Read:** all riwayat, pages that fill the screen, zoom, instant switching, surah and juz lists, bookmarks, offline use. Built.
2. **Choose an ayah:** hold it to highlight, bookmark or share it as a picture. Built. Copying text comes later. Ayat are found from the markers drawn on the pages and checked against each riwayah's known numbering. A page that doesn't match is flagged, never guessed. Copying text only where we have checked text; elsewhere the ayah is shared as a picture.
3. **Search:** one box for words, surah names (Arabic or English), pages and ayah numbers.
   - Looks in the reader's riwayah first, then lists what is found only in others, each labelled. The riwayah never changes by itself. Text exists for seven riwayat; the rest use Hafs, and say so.
   - A space before means the word starts here, a space after means it ends here, no spaces means anywhere. When a space narrows the results, a line says so and offers all of them.
   - Tashkeel never matters. Hamza is optional, and exact matches come first. If nothing is found, a looser try ignores alefs, hamzas and doubled letters.
   - ى and ي, and ة and ه, are different letters. A setting makes them the same; off at first.
   - Words may run on into the next ayah, but not into the next surah.
   - Results are drawn from the mushaf pages, never typed.
   - No search by meaning.

   - Filters that can be combined: start or end of the ayah, surah or juz, a word it must have, a word it must not have, and where the letters differ from another riwayah.
   - Built.

   **3.5. Flowing ayah text:** in search results and shared pictures, an ayah starts at the right and runs on, instead of keeping the empty space of the printed line. The words are still the mushaf's own drawings, moved and never typed. Built. The mushafs draw each word in one go, so the app can tell words apart: in Hafs, 6,230 of 6,236 ayat have exactly as many words as the published text. Stages 8 and 9 can build on this.
4. **Tafsir and meanings:** in the chosen language, from sources we may include.
5. **Listen:** play from an ayah, repeat, download. Ayah by ayah only where reliable timings exist.
6. **Daily use:** khatmah plan, reading history, notes, backup to a file.
7. **Review the mushafs against credible sources:** compare every page with published mushafs and texts, such as those of the King Fahd Complex, riwayah by riwayah: words, marks, stops, ayah ends and numbers.
   - Seven riwayat have a published digital text to compare with. The other thirteen need printed mushafs or scholarly references, checked by eye.
   - Every difference is shown to a qualified reviewer with both sources side by side. Nothing is changed automatically.
   - Every approved correction is listed with its reason and sources, as `mushaf/ayah_numbers.json` does for ayah numbers.
   - This comes before tapping words and our own layout, because both build on it.

   **7.5. Text for every riwayah,** so that search covers all twenty. Seven have a published text; thirteen are searched in the Hafs text today.
   - First look for published texts we may include.
   - For the rest, start from the closest riwayah that has a text and apply the known differences, from published datasets of the qiraat.
   - Check the result against the mushaf itself: every printed word is known, so a word whose letters are drawn differently must be a listed difference, and the other way round.
   - A text made this way is for searching only and says how it was made. Quran text shown in the app still comes only from the mushafs, or from a text approved in stage 7.
8. **Tap a word:** how each riwayah reads it. Needs a map from shapes to words, and a review of the differences.
9. **Our own mushaf (final stage):** one layout, easy on the eye, for all riwayat. The same words sit on the same lines and in the same places, so switching changes only what is really different and nothing jumps.
   - Needs a checked text for every riwayah; today 13 have none. Text is never made by editing Hafs.
   - Needs a font that covers the marks of every riwayah and that we may include.
   - Ayah numbers differ between riwayat, so lines must leave room for markers that come and go.
   - Every page needs review by someone qualified before release. The printed mushafs stay available beside it.

Prayer times, adhan, qibla and hadith are out of scope.

## Known limits

- The mushafs were printed with different line spacing, so lines shift a little between riwayat. A shared line grid would fix most of it; the lines separate cleanly on all pages.
- Switching keeps the page, not the ayah. The same page held the same ayat in the samples checked, not yet on every page.
- Ishaq and Idris use the same mushaf.
