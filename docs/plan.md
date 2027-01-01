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

   **3.5. Flowing ayah text:** in search results and shared pictures, an ayah starts at the right and runs on, instead of keeping the empty space of the printed line. The words are still the mushaf's own drawings, moved and never typed. Built. The mushafs draw each word in one go, so the app can tell words apart: in Hafs, 6,230 of 6,236 ayat have exactly as many words as the published text. Stages 4.5 and 8 can build on this.
4. **Tafsir and translation:** for the chosen ayah, in the chosen language.
   - Main source: the [database of the Tafsir Center for Quranic Studies](https://huggingface.co/datasets/tafsircenter/tafsir-mcp-data), published under CC BY 4.0. It has Al-Muyassar, Al-Mukhtasar (Arabic and English), As-Saadi, Al-Baghawi, Ibn Kathir and At-Tabari.
   - English translations from [QuranEnc](https://quranenc.com): Noor International Center (Saheeh International), Rowwad, and Hilali and Khan. Its terms allow republishing with no change to the text, with the source and version number shown, and kept up to date.
   - **Downloads:** nothing is downloaded until the reader chooses it. The surah being read comes first, so the text appears quickly, and the rest follows. After that it works offline.
   - A screen in settings lists every tafsir and translation with its size: download all, or one by one, and delete.
   - Tafsirs follow the ayah numbers of Hafs. Where a riwayah divides ayat differently, the right part is found by position, and the app says which numbers it covers.
   - The text is shown exactly as published, with its source.
   - Built: a sheet from the bottom, or beside the page on wide screens. Swiping moves between ayat.

   **4.5. Choose a word:** holding a word chooses that word. A button in the pop-up switches to the whole ayah, and holding an ayah number chooses the ayah at once.
   - **In other riwayat:** the same word cut from each mushaf, never typed, with riwayat that draw it alike put together. A tap opens that riwayah at the word.
   - **How it is read:** the note on qiraat for that word, for differences the drawing alone can't explain. Always in Arabic, also when the app is in English.
   - The word opens in the same sheet as the ayah: swiping moves between words, and changing between meaning, grammar and form, or between word and ayah, is smooth.
   - **Books on the qiraat** the owner asked for: the qiraat section of Al-Mawsuah al-Quraniyyah, as in Al-Bahith al-Qurani, and Al-Mudih fi Wujuh al-Qiraat by Ibn Abi Maryam. To check first: a source we may republish, and whether the text can be matched to ayat.
   - **Meaning, root and grammar** of the word, from the same database, which has them for all 77,432 words. They are in Arabic only.
   - Needs a map of the words of all 20 mushafs. The words are already separated (3.5); matching them must be checked, and a word that can't be matched is left out, never guessed.
   - Built. The qiraat section of Al-Mawsuah al-Quraniyyah is one of the texts of an ayah, beside the tafsirs. It is read live from the official [Quranpedia API](https://api.quranpedia.net/api-docs), which is free for apps. Its text is not in this repository or in the offline files: the site's licence says contemporary books remain their owners'. Al-Mudih is still to be checked.
   - Offline only with permission from the owners of the book; a message asking for it is ready. The open questions are in [licensing.md](licensing.md). The owner does not want «إتحاف فضلاء البشر» instead: too big, and not divided by ayah.
   - Meaning, grammar and form are written for Hafs. A word drawn otherwise in the riwayah on the screen says so. To do: a source that explains such words in the other riwayat.
   - For review: in Qalun's mushaf, the last letter of «الكافرين» in 2:34 has no fatha, the only such place there.
   - For review: three notes on «يشاءون» speak of stopping on it as if the hamza were its last letter.
5. **Listen:** play from an ayah, repeat, download. Ayah by ayah only where reliable timings exist. Built, with 321 recitations of all the riwayat. To check on a phone: playing with the screen locked.
   - Added: Ash-Shu'ara and An-Naml 1 to 14 in Ruways, read by Sheikh Abdul Fattah Al-Marsafi (died 1409 AH), the first recitation we host ourselves.
6. **Daily use:** khatmah plan, reading history, notes, backup to a file.
   - Built: a khatmah for each riwayah, the places read lately, notes on ayat, and a backup file that covers all of them. Not yet tried on a real phone.
7. **Review the mushafs against credible sources:** compare every page with published mushafs and texts, such as those of the King Fahd Complex, riwayah by riwayah: words, marks, stops, ayah ends and numbers.
   - The sources are gathered and listed in [`sources.md`](sources.md). Eight riwayat have a digital text to compare with. The others are checked by eye against printed mushafs with the same pages, and against البدور الزاهرة.
   - First, give every letter shape a fixed number, so that a correction changes only its own page file. Today the numbers follow how often a shape is used, and can swap.
   - Look for marks the PDFs leave out: a word that has a mark everywhere in a mushaf but in a few places. Three small alefs in Al-Asbahani were found this way, for one word only.
   - Every difference is shown to a qualified reviewer with both sources side by side. Nothing is changed automatically.
   - Every approved correction is listed with its reason and sources, as `mushaf/ayah_numbers.json` does for ayah numbers.
   - Built: 693 corrections, all approved by the owner and in the app. Mistakes that most mushafs share can remain in the twelve without a digital text, in words that the other eight read differently.
   - This comes before our own layout, which builds on it. The word matches and qiraat notes of 4.5 are reviewed here too.

   **7.5. Text for every riwayah,** so that search covers all twenty. Seven have a published text, and no open text of the other thirteen was found.
   - Built: the letters of the thirteen are read from their own mushaf pages, by `mushaf/page_letters.py`. See the [journey](journey.md). It also found ten more misprints, now corrected.
   - This text is for searching only. Quran text shown in the app still comes only from the mushafs, or from a text approved in stage 7.
8. **Our own mushaf (final stage):** one layout, easy on the eye, for all riwayat. The same words sit on the same lines and in the same places, so switching changes only what is really different and nothing jumps. The layout and the letters will probably follow the owner's favourite mushaf: the first Madinah mushaf of the King Fahd Complex, in the handwriting of Uthman Taha (1405 AH, [scan](https://archive.org/details/mushaf_madinah_tercetak)). The owner loves its letters, layout, care and colours.
   - The owner first wanted that mushaf as an inspiration only, then chose to copy its first edition (1405 AH). The copy is a private trial: its pages, scans and shapes stay out of this repository and the app until the rights are settled. All 604 pages are done for all 20 riwayat. The programs are in the branch `own-mushaf`.
   - Letters: our own font, drawn by us and not built on any other font, as the owner decided. Every place on the page has its own shape, as in handwriting: nothing is drawn once and repeated. Sharing is only between riwayat, where a word is the same. Only letters written by us go into the public app. The trials on pages 8 to 15 used [DigitalKhatt Old Madina](https://github.com/DigitalKhatt/oldmadinafont) (SIL Open Font License 1.1).
   - Thickness, the owner's decision: light is the default, and medium is in the settings. Both are written with the same movements in the same places, so switching moves nothing on the page.
   - Built: all 604 pages in Hafs, in the app as the second mushaf, chosen in settings. Uthman Taha, whose handwriting it is based on, is credited. Next: the other riwayat.
   - Needs a checked text for every riwayah; the texts of stage 7.5 hold letters for searching, not all marks, so 13 still need one. Text is never made by editing Hafs.
   - The fatha over «أ» should sit a little higher than in the PDFs, as the owner asked in the review.
   - Measured: against Hafs, the PDFs put 59 to 125 words on another page and 4,153 to 16,615 words on another line, depending on the mushaf. One fixed layout removes all of that.
   - Tried on pages 8 to 15 in Hafs and Shubah with `mushaf/own_page.py`: every word has one fixed place for all riwayat, wide enough for the widest form.
   - The place and width of each word follow the favourite mushaf. Two questions to settle before release: may the digital mushaf of the Complex be adapted, and what are the rights of the 1405 AH edition? They do not stop the work.
   - Sources stay apart from the pages we make. The Complex is credited, and our pages are never presented as issued or approved by it.
   - Where nothing was measured, lines are filled as in the favourite mushaf: long last letters, the wide ك, then many small steps, following the rules of the font.
   - Letters that differ keep the colours of the present mushafs: magenta, and blue for a letter merged into the next one.
   - Next: more variants, letter by letter, as was done for the ك: count what the calligrapher does, describe it in words, and draw it. Then riwayat whose words or ayat are divided otherwise.
   - Ayah numbers differ between riwayat, so lines must leave room for markers that come and go.
   - Every page needs review by someone qualified before release. The printed mushafs stay available beside it.

**Far future, after everything above:** in Al-Mawsuah al-Quraniyyah, find the part on a chosen word. The book goes ayah by ayah, and in each ayah by word.
   - Tried once on all 3,534 headings: 3,312 (94%) were matched to a word of the ayah. A heading is a line that ends with a colon. Its letters are compared with the words of the ayah in Hafs, without hamzas, alifs, waws and yas (`BONE` in `apps/web/book.js`), and if the whole heading fails, its last words are tried, because some headings are run together with the line before.
   - The other 222 are mostly misprints, or lines that are not headings. The rest of the ayah must stay visible, so that a failed match hides nothing.

**Far future, after everything above:** for riwayat that have published recordings but no ayah timings, make the timings with free, open models, check them, and publish them for everyone.

**Later stage, rewards and reminders for the khatmah:** once there is an Android app, which can send reminders on time and offline. The aim is for readers to encourage themselves. The design is not decided yet. Ideas so far:
- A reminder at a time the reader chooses, with today's pages, and none once they are read.
- A page border that grows with the khatmah, and a shelf of finished khatmahs with a place for each riwayah.
- Days read are counted, and a missed day never sets the count back to zero.

**Later stage, smaller recordings for slow internet:** the 320 recitations take about 406 GB. Opus at 24 kbps makes a 128 kbps recording about four times smaller, and stays close to the original by PESQ, a standard measure of speech quality (4.28 of 4.64 for Al-Husary in Qalun). At seven times smaller the loss is plain. The copies need a host: GitHub recommends under 5 GB for a repository, and browsers cannot keep files from its releases. Hugging Face and Cloudflare R2 are the candidates.

**Later stage, our font for everyone:** export the letters of our own mushaf as an ordinary font file and share it freely, so that anyone can use it. We may use it in our other app too.
- It is our own drawing, so the licence is ours to choose: an open one that lets apps bundle it.
- Give it a name of its own.
- The rules that our pages follow in code, such as which letters grow long, must move into the font where they can, so that it also works outside our app.

**Web app, full screen on phones:** a full screen mode that hides the phone's status bar at the top and its button bar at the bottom, because some phones keep both showing and the page loses that space. It needs a switch in settings, an easy way out, and a check on phones with a camera cutout. iPhones may not allow it for web apps, so check what they can do.

**Later stage, a shorter credits list:** keep in the app only the credits that are needed, after checking what each licence asks for. The rest stays in `licences.txt`.

**After the far future:** build the web app with Vite, with real modules instead of parts joined into one file.

Prayer times, adhan, qibla and hadith are out of scope.

## Known limits

- The mushafs were printed with different line spacing, so lines shift a little between riwayat. A shared line grid would fix most of it; the lines separate cleanly on all pages.
- Switching keeps the page, not the ayah. The same page held the same ayat in the samples checked, not yet on every page.
- Ishaq and Idris use the same mushaf.
- Rachid Belalya in Warsh, surah ash-Shuara (26): the project owner heard a very bad cut in the recording. The files come from Quranpedia, one per ayah. To do: find the ayah, and look for a better cut or another copy.
