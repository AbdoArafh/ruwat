# The journey

How Ruwat was made: what we tried, what went wrong, what we chose and why. Newest at the bottom. Written so that posts can be made from it. The pictures are of the app as it really was at each step, rebuilt from this repository's history. Numbers were measured on the version of that time; the commit beside each step shows the exact change.

## 1. One small file instead of twenty big ones (`eff6469`)

- **Problem:** the twenty mushafs are PDFs of about 95 MB together. That is too much for a slow or limited connection.
- **What we saw:** a mushaf page uses the same letter drawings again and again. In all twenty there are only 994 different ones.
- **What we did:** keep each drawing once, then only where it stands on each page: about 12.6 million letters.
- **Result:** one file of about 9 MB. No letter was typed or redrawn, and all 12,080 pages were drawn again and compared with their PDFs. Nine differ slightly, by a decorative line or a few pixels.
- **Also:** all pages live in one format, so changing the riwayah is instant and works without internet.

## 2. The mushaf button

- **Goal:** compare riwayat while reading, without losing your place.
- **What we chose:** hold the button and slide through the names, or tap it to open the list. The page changes at once and never moves.
- **Dropped:** a separate compare screen, and swiping the names. One button was enough.
- **A bug worth telling (`86fa9a4`):** a quick second tap on the button could change the riwayah by itself.

## 3. Name, logo and licence (`cab8616`, `f97a71a`)

- **رواة** means "the narrators", the people through whom the readings reached us.
- The code is GPL-3.0: free to use and change, but versions that are released must stay open. The mushaf pages keep their own rights.

## 4. The misprinted ayah numbers (`e43aa0c`)

- **How they showed up:** to know where each ayah ends, the app reads the number inside every marker. Some made no sense, such as 1390 for 139.
- **What we did:** compared every marker with the known count of each riwayah and corrected 190 numbers. Each one is listed in `mushaf/ayah_numbers.json` and was reviewed by the project owner.
- **Rule from then on:** nothing on a page changes unless it is listed, with a reason and an approval.

![The same marker in Ruways, page 373: 1390 in the PDF, 139 after the correction](pictures/ayah-numbers.png)

## 5. Choosing an ayah (`ab037eb`, `959b678`)

- Hold an ayah to highlight, bookmark or share it.
- The first design was a bar at the bottom. It became a small pop-up beside the ayah, closer to the finger and the eye.
- The ayah is found from the page itself, in each riwayah's own numbering, because the riwayat don't all end ayat in the same places.

![A chosen ayah: first with a bar at the bottom of the screen, then with a small pop-up beside it](pictures/pop-up.png)

## 6. Living on a phone (`881d1e7`, `2ebd2cc`)

- Updates install by themselves, and the page you were on survives even if the phone closes the app suddenly.
- The back button used to close the whole app. Now it closes what is open, one step at a time.

## 7. Search that respects the text (`69bc2dd`, `1e9adfe`)

- Your riwayah comes first. Words found only in others are listed apart, with their names. The riwayah never changes by itself.
- A space marks the edge of a word, so you decide whether to look for a whole word or a part of one.
- ى and ي are different letters, and so are ة and ه, unless you say otherwise in the settings.
- Results are drawn from the mushaf pages, never typed.
- **Honest gap:** a digital text exists for seven riwayat. The rest are searched in the text of Hafs, and the app says so.

## 8. Ayat that flow (`c3bc0b5`)

- **Problem:** an ayah cut from a printed page keeps that page's line breaks and empty space, which looks broken in a search result or a shared picture.
- **What we saw:** in the PDFs the pen draws each word in one go, then jumps. The jumps show where words begin and end, with no digital text needed.
- **Result:** ayat start at the right and run on naturally, still in the mushaf's own letters. In Hafs, 6,230 of 6,236 ayat gave exactly as many words as the published text.

![Al-Fatihah 7 in search: cut from the page with its empty space, then as running text](pictures/flowing-text.png)

## 9. The kasra that lost its word (`bfe80e9`, `ba93a31`)

- **Found through flowing text:** in Shubah 42:53, a kasra stood alone after the marker of the ayah before.
- **First step:** we removed it as a stray mark. That was only half right: its word, صراط, was then still missing a kasra.
- **The likely reason:** in the mushaf of Hafs that word ends the line above, exactly where the kasra stood. In Shubah the word moved to the next line, and its kasra seems to have stayed behind.
- **Final step:** the same kasra was put back on its word, where the other mushafs have it. One mark moved among 12.6 million.
- **Lesson:** a mark that looks wrong may belong somewhere else. Look for its home before removing it.

![Shubah, page 489: the kasra after the marker of ayah 52, then under the word it belongs to](pictures/kasra.png)

## 10. Easier on the eyes

- **Question:** why did the same page feel easier to read in an older app?
- **Measured on the same page, at the same size:** the older app made letters about 19% taller at nearly the same width, opened the lines by about 20%, and filled the screen. Ours kept the printed shape and left the bottom of a tall phone empty.
- **Three options were drawn side by side:** more space only; letters 10% taller; letters 19% taller.
- **Chosen:** 10%. It is hard to notice as a stretch, and still gives most of the comfort. Letters also become slightly heavier, and the lines spread to fill the screen.
- **Every screen:** it happens only where there is room. Half screens, landscape and other short windows keep the printed shape and scroll. Very tall, narrow windows stop at 1.4 times the printed line spacing, so that lines don't drift apart.
- **Checked:** all 604 pages for each of the 21 names in the list. No letter left its line or its place in the line.

![Shubah, page 490 on a tall phone: before, and after filling the screen](pictures/full-screen.png)

## 11. Decoration, like a printed mushaf

- **Request:** mushaf themes, with the plain look staying the default. The first try was four new colour sets. That was a misunderstanding: what was meant was decoration. The colours went back to the original four.
- **Not only ornament:** in some printed mushafs the frame itself says where you are. So the bands hold the surah, juz, riwayah and page, and a heading before each surah holds its place in the order and its number of ayat.
- **Where headings go:** this mushaf prints no headings, so lines move apart to make room. No letter is touched.
- **What went wrong:** the first drawings had two bars above and two below, because the frame sat next to the app's own bars. They became one band. The button's icon was also drawn filled in the samples, and looked wrong; the real outline icon came back.
- **Five styles:** copper, geometric, Ottoman, Mamluk and Maghribi. Copper follows a look the owner saw in another app, drawn again from nothing. Every ornament is drawn by code from simple shapes, so all of them together add about 10 KB. The calligraphy for surah names adds 88 KB.
- **The first two pages:** our first version was a frame around a bare page, then an oval on a flat colour. Open projects mostly show the same: a circle on plain green. So we looked at scans of printed mushafs, and they share one plan: a pointed crest with fine rays, a woven strap, scrolls with lotus flowers, a scalloped window, and a cartouche above and below joined to it by a loop.
- **Chosen:** the same plan, drawn by us in each style. In print the lower cartouche holds only an ornament. Here it holds the riwayah and page number, so these pages need no other bars.
- **Speed:** on a processor slowed four times, an opening page took up to half a second to draw. Its scenery is the same in every riwayah, so it is now drawn once and kept: changing riwayah takes about 0.05 seconds.
- **Checked:** 114 surahs headed in every one of the 20 mushafs; no heading touches a line; no letter leaves the window in 294 combinations of page, riwayah and screen size; and the plain look is the same as before, pixel for pixel, on 225 pages. That last check caught a mistake: 54 pixels of empty paper at the end of pages on half screens.

![An-Nisa and Al-Maidah, page 106: plain, copper, Ottoman](pictures/decoration.png)

![Al-Fatihah: plain, copper, Ottoman](pictures/opening.png)

## 12. Five stray dots, and choosing sources for tafsir

- **The dots:** while testing decorations, a dot stood out before the last marker of Shubah, page 604. The same dot shape appears only five times among 12.6 million letters and marks, and never belongs to a letter. All five were removed, after the owner approved it. A comparison of all 12,080 pages with the old file shows that nothing else changed.
- **Tafsir sources:** most open collections offer dozens of tafsirs without saying who allowed it. The Tafsir Center for Quranic Studies publishes its own database under CC BY 4.0, with six tafsirs, one of them also in English.
- **A surprise in the same database:** the meaning, root and grammar of every one of 77,432 words, and a note on how the readers differ in 29,674 of them. So choosing a word moved from stage 8 to 4.5.

## 13. Reading tafsir beside the page

- **Request:** several tafsirs and translations, downloaded quickly, all or one by one; swiping moves to the next ayah, and everything changes smoothly.
- **A sheet, not a window in the middle:** it rises from the bottom, so the ayah stays in sight above it. Pull it up for more room, or down to close. On wide screens it stands beside the page that holds the ayah, and changes sides when the ayah does.
- **Swiping** goes the same way as turning pages. The page follows, and turns when the next ayah is on another page.
- **Ten texts, 22 MB, nothing downloaded in advance:** Al-Muyassar, Al-Mukhtasar, As-Saadi, Al-Baghawi, Ibn Kathir and At-Tabari in Arabic; Saheeh International, Rowwad, Hilali and Khan, and Al-Mukhtasar in English. Each text is cut into pieces of about 90 KB. The piece with the open ayah comes first, so even At-Tabari, 8.7 MB, opens after a download of about 0.1 MB. The rest follows, nearest first, and then works without internet.
- **Every riwayah:** these texts follow the Hafs count. In Warsh, ayah 2 of Al-Baqarah is ayah 3 in Hafs; the app opens the right text and shows both numbers. In 11 of the mushafs, checked in full, no ayah was skipped except the basmala, where it is not counted as an ayah.
- **Found in the source:** four long passages of Al-Baghawi (4:43, 17:4, 18:10, 33:9) are exactly 32,767 characters long, the most an Excel cell can hold. Their ends were lost before they reached us. The app says so there instead of pretending the text is whole.
- **Footnotes** of the editors were inside the sentences, 68,785 in At-Tabari alone. They became small numbers that open on a tap.
- **Fewer words:** each row first had a button saying "Download". Ten of them in a column were heavy, so each became an icon. "Download all" is an icon too, and asks first, with the number of texts and their size, so that a slip of the finger does not start 22 MB.
- **Less on the sheet:** keep and share were tried at the top of the sheet and made it crowded. They were first made too many there, five in a row; then they took the place of the two arrows, which only repeated the swipe and the arrow keys.
- **Buttons:** solid blue blocks with sharp corners did not belong with the thin lines and paper colours around them. Every button now has a thin line, soft corners and a light tint, in all four colours.
- **A new typeface for the app itself:** the serif Markazi Text gave way to a sans-serif, for a more modern look. Three were compared inside the app: IBM Plex Sans Arabic, Vazirmatn and Readex Pro. Readex Pro won: Arabic and English by one hand, so they sit level side by side, the letters needed for names such as Allāh and Raḥmān, and clear text with full vowel signs. It also takes 31 KB instead of 48. The mushaf pages and surah names are not touched by this.
- **Checked:** a download that fails, a wrong file, closing in the middle, deleting one text, and reading without internet. The longest text, about 170,000 characters, appears in about 0.1 seconds on a processor slowed four times.

![Before: hold an ayah to keep or share it. After: the tafsir beside the page, and the list of texts](pictures/tafsir.png)

## 14. Choosing a word

- **Request:** holding a word chooses the word, and a simple button changes to the ayah. The word shows how every riwayah has it, and its meaning and grammar, all in the same sheet, with a swipe to the next word.
- **A map of words:** the mushafs are drawings, so nothing said which word in Warsh is which word in Hafs. Words are now matched by the shapes of their letters, in order, between two ayah ends that all share. 141 of 1.55 million were left without a match (now 111, see 16 and 17), and the app says nothing about those instead of guessing.
- **Tested against published texts:** seven riwayat have one. In each, at most 17 of about 77,400 words did not line up, mostly where the mushaf draws two words together. The other thirteen have no such text to test against. Finding the word under a finger was tried for every word on every page of all 20 mushafs, with no wrong word.
- **What went wrong first:** pause signs filled the gap between two words, and 427 ayat had words stuck together. Three pause signs were also missing from the list. Five odd ayat are left and are handled by hand.
- **Alike or not?** The word «يوم» in Al-Fatihah first came out as four different drawings that looked the same: a wider letter, or a vowel sign a hair higher. The app now knows which shapes are the same letter, learned from words that Hafs itself writes the same, plus 29 pairs checked by eye. 52,294 of 77,432 words are now drawn alike everywhere, up from 46,868. Some words still show two tiles that differ only in style.
- **The safety check that found something:** the program stops if two different words ever look alike to it. It stopped on «دون» in 33:17. The Hafs page has a fatha there; the published Hafs text has a kasra. In As-Susi, an ayah marker of surah 8 stood after the second «كان مفعولا», in Ad-Duri after the first. See 15.
- **Al-Baghawi is whole again:** the ends of the four cut passages were found in another copy. The letters before the cut are the same in both, apart from «ﷺ» written out and small typing errors.
- **A note in the wrong place:** the database had a second note on a word of 50:35 and none for «شاء» in 43:20. The extra note was the same as 14 other notes on «شاء», so it was moved. Notes on «يشاء» also looked doubtful. See 15.
- **A book that is not inside:** the qiraat section of Al-Mawsuah al-Quraniyyah is on several websites, but none of the pages checked says who allowed it. So the app opens the ayah in it on tafsir.app instead of copying it.
- **Caught before release:** the new button sits in the middle of the sheet's top edge, and a drag that began on it did nothing. A drag now works from any button there, and a tap still presses it.
- **Size:** 63 KB for the map, inside the app. The notes are 4 MB, downloaded only on request, with the open word first.

![Before: holding chooses the ayah. After: holding chooses the word, with its reading in every riwayah](pictures/word.png)

## 15. Three misprints and forty notes

- **The owner reviewed the finds of step 14:** the fatha of «دون» in 33:17 is a misprint, and As-Susi follows Ad-Duri in 8:42.
- **Correcting without typing:** the kasra is the same shape the mushaf uses under the same letter elsewhere, at the same place. In As-Susi, moving a marker moves the words after it, over eight lines. They took the places they have on the same page of Ad-Duri, and kept their own shapes and colours, so the joined «منامك قليلا» of As-Susi stays. The page has the same 987 shapes as before.
- **Checked:** of 12,080 pages, exactly these three changed. The third came from a last look before reporting: Ruways had the same fatha as Hafs, and the other 18 mushafs a kasra.
- **Forty wrong notes:** the word database said that Hamzah, Ibn Dhakwan and Khalaf have imala in the present tense, «يشاء», «نشاء» and the like. No reader has. The mushafs show it: imala is drawn in the past, «شاء», and never in those forty places. The wrong claim was taken out of the notes and nothing was put in. The first report said about 15; a full count gave 40.
- **Left open here, closed in step 19:** for 41 of 56 places of «شاء», the database does not mention the imala that the mushafs draw.
- **Download by language:** Arabic and English each have their own "download all", with its size and a question first.

![Before and after: the kasra of 33:17, and the ayah marker in As-Susi](pictures/two-misprints.png)

## 16. "You didn't find 141 words? Show me"

- **The owner's question** led to a list of every word without a match, drawn as printed, and to three discoveries.
- **A bug:** where a word touches an ayah number, the app took both for the number, and the word could not be chosen. The number is now always a piece of its own. 25 words came back, and 116 are left.
- **What the 116 are:** 44 are the four words of the basmala in 11 mushafs that do not number it as an ayah. 18 are real differences between readings: «أو أن» read «وأن», «هو» not read in 57:24, and «لا أقسم» read as one word. 48 are printed touching the next word, often because the reading joins them. One is a word printed in two pieces.
- **The other five look like misprints:** in 2:200, «من» is missing in the PDFs of Ibn Wardan and Ibn Jammaz. An ayah number stands one word late in Qunbul 3:194, Ruways 5:90 and Khallad 74:18.

## 17. A missing word and three late numbers

- **The owner's answer:** correct all five.
- **The missing «من»:** not typed. The PDFs of Ibn Wardan and Ibn Jammaz print the same two words, «من يقول», whole in 2:8. Both words were copied from there, in the same mushaf and the same size, and set with equal spaces. The stray noon in Ibn Jammaz went with the damaged words.
- **The late numbers:** no letter was added or removed. In Qunbul and Khallad the line took the places it has in another mushaf with the same letters in the same size. In Ruways the number ends the line, so it and «يأيها» changed places.
- **What went wrong:** Khallad's line first took its places from al-Susi, whose page is slightly wider, and stuck out 6 points past the margin. Hisham's page has the same width. The converter now stops if the margins differ.
- **Checked:** of 12,080 pages, exactly these five changed. The words left without a match went from 116 to 111.
- **Safety:** each correction is listed with its page and place, and the converter stops if the page is not as listed.

![The five places before and after](pictures/five-misprints.png)

## 18. A book that can't be inside, but can be read

- **The problem:** the owner wanted the qiraat section of Al-Mawsuah al-Quraniyyah in the app, ayah by ayah. Its author died in 1994 and no permission to republish it was found, so its text could not go into a public repository.
- **What was tried:** showing the tafsir.app page inside the app. The site does not allow being shown inside another.
- **What was found:** Quranpedia has the same book, and an official API that is free for apps, needs no key and may be called straight from a phone. So the reader's phone asks Quranpedia, and nothing of the book is stored in the app or the repository.
- **Finding the ayah:** the API gives printed pages, not ayat. A script read the 764 pages once and wrote down only numbers: which page has which of the 2,274 headings. A tap now fetches one to three pages, about 3 KB, instead of a whole surah, 45 KB for al-Baqarah.
- **What went wrong:** trusting the numbers printed before the ayat. 21 are misprinted, such as 348 for 248. The quoted words decide now. Five page numbers in the source also had digits too many, such as 852 for 85.
- **Checked:** for all 2,274 headings, the pages fetched give exactly the same words as the whole book.
- **For the reader:** it opens in place in the Readings tab, after a tap, and needs internet. Without it, the app says so and offers to try again.

![The book under the notes on a word](pictures/book-live.png)

## 19. One word, five misprints and 41 notes

- **The question:** the owner read a note on «شاء» that mentions imala and asked why others don't. Of the 56 places of the word, the notes on 15 have it, all in the same words. The other 41 leave it out.
- **The source:** Al-Nashr by Ibn al-Jazari (2:59 and 2:60) says that Hamzah reads «شاء» with imala wherever it comes, and Khalaf and Ibn Dhakwan with him. The mushafs draw it so.
- **The notes:** the 41 now have the words of the 15 for stopping on «شاء». Their notes on joining it to the next word are as they were.
- **The mushafs:** the same check found five misprints. In Khalaf 6:35 and Khallad 25:10, 25:45 and 25:57, a fatha is printed over the imala dot; the fatha was removed. In Ibn Dhakwan 80:12 there was a fatha and no dot; the word was copied from 80:22, further down the same page.
- **Checked:** of 12,080 pages, exactly these five changed, and of 77,432 notes, exactly 41.
- **The book again:** the front and last pages of all eleven printed volumes of Al-Mawsuah al-Quraniyyah were looked at for a permission or a dedication. There is none, and no "all rights reserved" either. So it stays read live, and a message asking for permission was written.

![«شاء» before and after in the five places](pictures/shaa.png)

## 20. Installing the app

- **The problem:** the button for adding the app to the home screen was small, deep in Settings, and missing in browsers that make no offer themselves.
- **What was chosen:** the app asks once, when the reader has turned three pages and rests on one, never over an open panel. "Not now" is final.
- **In Settings:** an Install button stays until the app is installed. Where the browser has no install window, as on iPhone, the row says which menu to use.
- **Limit:** only the browser can install. Chrome on Android opens its own window after the tap; Safari on iPhone gives apps no way to ask.
- **What went wrong:** on the owner's phone the button worked but the question never came. It gave up if the bars were open, or if Chrome's offer came after the third page, which it often does. Now it waits for the offer and for open panels to close, and open bars don't stop it.
- **Checked:** 20 checks in desktop Chromium with a stand-in for the browser's offer, with swipes too. The button was also used on a real phone.

![The question, in Arabic and English, and the button in Settings](pictures/install.png)

## 21. A tab for the book

- **The problem:** Al-Mawsuah al-Quraniyyah was a folded line at the end of the notes on the readings, and easy to miss.
- **What was tried:** the notes and the book side by side, then a tab that shows only the part on the chosen word. The owner chose a tab with the whole ayah, as the book has it. Finding the word worked for 94% of the headings, and waits in the plan for the far future.
- **What was chosen:** its own tab, Al-Abyari, after Readings. Readings holds only its own notes again. The book is asked for only when its tab is open.
- **Said in the tab:** the book also lists irregular readings, which are not recited, so a line under the text says so.
- **Licence questions** that are still open now have [a page of their own](licensing.md).

![The book under the notes before, and in its own tab](pictures/book-tab.png)

## 22. The book goes to the ayah, and a word says when it differs

- **The book's place:** Al-Mawsuah al-Quraniyyah speaks of ayat, so its tab moved from the word to the ayah, beside the tafsirs. It is added from the list of texts, which has a new group for the readings, and still nothing is asked for until its tab is open.
- **Word or ayah:** the button that said "Ayah" or "Word" is now two arrows: opening, for the whole ayah, and closing, for a word. A tap on the chosen word also opens to its ayah, with no button.
- **Meanings follow Hafs:** the owner noticed that meaning, grammar and form are written for Hafs only. In 2:10, for example, Qalun reads one word with a shadda that Hafs does not have, and its meaning changes from lying to denying. Where the mushaf draws a word otherwise than Hafs, a line above the explanation now says so: 2,169 words of 77,432 in Qalun, 9,804 in Warsh. This goes by the drawing, so it also counts words whose meaning is the same.
- **Checked:** 13 new checks and all the earlier ones, in a desktop browser at phone sizes.

![The labelled button before, the arrows, and the line on a word that differs from Hafs](pictures/word-ayah.png)

## 23. One box for one drawing

- **The problem:** the owner saw the same drawing in two boxes. For «الكافرين» in 2:34, Ruways stood alone although his word looks exactly like that of Warsh and Al-Duri. His mushaf uses another shape number for the same dot.
- **The rule:** only what is clearly the same drawing goes together. A word drawn differently keeps its own box.
- **First idea, dropped:** group by the reading, not by the drawing. The owner asked only for the repeated boxes to go.
- **What was done:** each pair of shapes was laid over each other as it is drawn on the page. Pairs that cover at least 94.5% of each other at the same height count as one. Fatha and kasra have the same form, and only the height tells them apart. 17 letters that are a little wider were added by eye. 378 pairs in all, in `mushaf/alike.json`.
- **What went wrong:** the check drew the merged words and found some that were not the same, with and without a small ya or a madd. An old rule ignored an added mark. It hid real differences between riwayat, so it was removed.
- **Result:** 5,168 words lost a repeated box, and 2,237 gained one that had been hidden. 51,194 words are now drawn alike in all 20 mushafs, 52,294 before.
- **Found on the way:** in Qalun's mushaf the last letter of that same word has no fatha, the only such place in his mushaf. It is left as printed until the owner decides.
- **Checked:** every merged word mark by mark, the unusual ones by eye, and all the earlier tests, in a desktop browser at phone sizes.

![Two boxes with the same drawing before, one after](pictures/same-drawing.png)

## 24. Listening

- **Wanted:** play from any ayah, repeat, and keep a surah or the whole Quran on the phone, with screens like those of the tafsirs. As many reciters as possible.
- **Where the recitations are:** the Quranpedia API lists them for every riwayah, with files on its own site and on mp3quran.net. There are 320 in the app: 237 of Hafs and 83 of the others. Every one of the 20 narrators, and the second way of Warsh, has at least one recorded ayah by ayah. 313 can be followed ayah by ayah; the other 7 play whole surahs.
- **Problem:** a recording does not always count the ayat as the mushaf does. Playing "ayah 5" from the number alone would light the wrong ayah.
- **Chosen:** `mushaf/reciters.py` finds the count of each surah from the number of its files, and between two ways with the same number, from the lengths: a longer ayah takes longer to read. It looked at every ayah file of the 32 recitations outside Hafs that have them, 206,317 addresses. Nearly all follow the mushaf. All of them count al-Fatihah from the basmala, and al-Mulk has 31 ayat in the Warsh recordings.
- **Gaps:** 18 of those 32 recitations lack an ayah or a few. They are listed, and the player passes over them. The screen says so.
- **Whole-surah files** are followed by published times. A reciter often goes back and repeats, so an ayah is over only after its last time.
- **The page follows the voice,** unless the reader has turned to another page or chosen an ayah. Tapping the name in the player goes back. After a change of riwayah, the reciter chosen for the new one waits at the same ayah.
- **Went wrong:** a missing file that was made ready early gave its error before its turn, and the player stopped there. Now it is asked for again at its turn, and passed over.
- **Downloads:** by surah or all together, after a question that gives the size. Sizes are measured for the files outside Hafs, and "about" for the rest.
- **Broke and repaired:** the player had a function named `tick`, and so did the list of riwayat. All parts share one scope, so the second replaced the first and all the names piled up at the top of the screen. The tests had only checked which riwayah was chosen, not where the names stood. The function was renamed, a test now measures their places, and `build.py` refuses two functions with one name.
- **Nothing plays by itself:** the first press of play in a riwayah opens its reciters. The chosen one waits for another press. Changing the riwayah or the reciter stops the voice at the same ayah.
- **Corrected after the first look:** the arrow of the drop-down lists touched the border, and two entries without any recording were taken out.
- **Tested:** real recordings of Qalun, Warsh and al-Asbahani, and short made sounds for everything else, in a desktop browser at phone, half-screen and wide sizes. **Not tested:** the real files of mp3quran.net, which hold all of Hafs and most whole surahs, because the building machine could not reach that site at first; and playing with the phone locked. Later, one file of each of its 286 recordings was asked for: all answer and can be kept, and Hafs by ayah and whole surahs were played.
- **Progress:** each surah had a bar and a percentage. The whole Quran and the list of reciters now have one too, by size.

![The player, its settings, the reciters and the download question](pictures/listening.png)

## 25. A rare recitation, with times of our own

- **Wanted:** Ash-Shu'ara by Sheikh Abdul Fattah Al-Marsafi, author of *Hidayat al-Qari*, may Allah have mercy on him. No list of recitations has it. The only copy found is [a video](https://www.youtube.com/watch?v=1BDmqJCn0Ro) of 58 minutes. At its end he says that it is Ash-Shu'ara and the opening of An-Naml in the reading of Ya'qub, and gives his name.
- **No times existed,** so we made them. [quran-fastconformer-ctc-ar](https://huggingface.co/mrmuminov/quran-fastconformer-ctc-ar), a free speech model trained on recitations, writes the letters it hears with the time of each. Those were lined up with the known letters of the surah. Only the times are used, never the text it wrote.
- **Checked three ways:** the recording was cut at different places three times, and 228 of 240 boundaries agreed within half a second; the rest were looked at one by one. Then every ayah was cut out by its times and heard again by itself.
- **What that caught:** he reads 112 and 113 twice, and 88 twice, the first time in one breath with 87. The app follows him back. He also joins the two surahs without a pause.
- **The count:** Ruways' mushaf has 226 ayat in Ash-Shu'ara, not 227. The times follow it.
- **Size:** 50 MB became 16 MB, in Opus at 32 kbps. By PESQ, a standard measure of speech quality, it scores 4.33 of 4.64 on average against the original, and 4.15 in the weakest of three samples.

## 26. Imams named together

- **The problem:** a card listed every riwayah, so «Shubah, Abu al-Harith, Al-Duri, Ruways, Rawh, Ishaq, Idris» filled three lines. «Khalaf» alone did not say which of the two he is.
- **The rule, from the owner:** when all the narrators of an imam agree, only the imam is named. Asim, Hamzah, Al-Kisai and Khalaf al-Ashir together are «الكوفيون», Nafi and Abu Jafar «المدنيان». Abu Amr and Yaqub are «البصريان», added after the first try; it shows on the cards of 2,688 words. Khalaf is written «خلف عن حمزة», apart from «خلف العاشر».
- **Warsh:** there are two mushafs of him, Al-Azraq and Al-Asbahani. «ورش» now means both, and each is named only where they part.
- **Checked:** each of the 1,733 different labels in the whole mushaf was turned back into its riwayat. All matched.
- **Found on the way:** «مالك» in al-Fatihah still had two cards with one drawing. The shapes were the same but stored in another order. 27 words had this, and are now joined.
- **What nearly went wrong:** the same change would have joined a 28th word, 26:193 in As-Susi, where the shadda is on another letter. All 28 were drawn and looked at, which caught it.

![The names on the cards before and after](pictures/grouped-names.png)

![Four words, one for each group and one for an imam alone](pictures/groups.png)

## 27. Three small alefs in Al-Asbahani

- **The problem:** the owner asked why Al-Azraq and Al-Asbahani had two cards for «إلى» in 2:14. The only difference was the small alef above its last letter.
- **What we found:** the PDF of Al-Asbahani leaves it out in 3 of the 265 places of the word: 2:14, 20:40 and 28:38. The other 262 have it, also where the word is read the same way, as in 2:36. So it is a misprint, not a reading.
- **What was done:** with the owner's approval, each was copied from the same word in the same mushaf (2:36, 20:38 and 40:37). They are listed in `mushaf/marks.json`.
- **What nearly went wrong:** three more marks made two shapes change numbers, 577 and 578. The list of shapes that look alike uses those numbers, so it had to follow.
- **Checked:** in all 12,080 pages exactly these three marks were added and nothing else changed. In the table of words, exactly these three changed.
- **Not checked:** whether other words miss a mark in the same way.

![The three words before and after](pictures/small-alef.png)

## 28. Small updates

- **The problem:** adding three marks made phones that keep the whole mushaf download all 9 MB again. The files were in a folder named after the whole mushaf, so any change gave all 77 files a new address.
- **What was done:** each file is now named after its own content, and the app carries the list of names. A file that did not change keeps its name, so the phone keeps it. Shapes and pages of two versions still cannot mix.
- **Measured** with one page changed: 1 file of the 77 downloaded again, 0.13 MB instead of 9.19. With the app itself and the ayah list, 0.40 MB in all. Afterwards the app was reopened with no internet, and the pages were drawn.
- **Still to do:** letter shapes are numbered by how often they are used. Three more marks made two shapes swap numbers, and that alone changed 55 of the 76 page files. Fixed numbers would end this.

## 29. A khatmah for each riwayah

- **Why one each:** the owner chose it. A reader can be in the middle of Hafs and of Warsh at once, and switching the page to compare moves neither.
- **The plan:** choose 7 to 90 days, from the beginning or from the open page. The app divides the pages and shows today's part, with its surahs and the day you finish.
- **What counts as read:** turning forward from a page that stayed open for eight seconds, if it is the next one. Flipping through, jumping to a surah, listening and other riwayat do not count. If it is wrong, one button says "I have read to this page".
- **The last page of the day:** a reader often stops there without turning, so it would never count. A small button appears on that page only: "I finished today's part".
- **A missed day** spreads the rest over the days left. After the last day the usual part goes on and the end moves, so the app never asks for a hundred pages at once.
- **What went wrong:** on wide screens the button covered the last line of the page. There, in decorated pages and in short windows it now comes only with the bars.
- **Tested** with a clock moved by the test, over missed days, past the last day and to the end of the Quran, in a desktop browser at seven screen sizes. Not on a real phone.

![Starting a khatmah, today's part, the button on its last page, and two riwayat at once](pictures/khatmah.png)

## 30. Places read lately, notes, and a backup file

- **Places read lately:** a page open for eight seconds is remembered, with its riwayah and day. Reading on moves the same entry along, so an evening of twenty pages is one place in the list, not twenty. The five latest are shown, and thirty are kept.
- **Notes:** hold an ayah number and tap the pencil. The note is saved while typing, with no save button to forget. It is tied to the place of the ayah, not to its number, because the numbers differ between riwayat: a note written in Hafs is on the same ayah in Warsh.
- **One tab for all that is kept:** places, notes, ayat and pages are in the bookmarks tab, so there is no fifth tab.
- **Backup:** the app has no accounts, so clearing the browser would lose everything. Settings can now save one small file and restore it. Recordings and tafsirs are not in it, because they can be downloaded again.
- **Restoring adds, it never replaces.** Of two notes on one ayah the newer stays, and of two khatmahs the one read later.
- **A file can come from anywhere,** so each part is checked and only sound parts are taken. The tests include a file that is not a backup, and one with false pages and code hidden in a note.
- **What went wrong:** hiding the empty number column of these rows squeezed their text into it, because the row is a grid. The tests passed; only the picture showed it.
- **Tested:** 38 checks in a desktop browser, with small, wide and half-height windows, dark and decorated pages, and both languages. The earlier tests were run again. Not on a real phone.

![The pencil, a note, what is kept, and restoring a backup](pictures/notes.png)

## 31. Seeing what is kept on the page

- **Problem:** the owner saved an ayah and wrote a note, and the page looked the same as before. Only the pop-up knew.
- **Tried and dropped:** a small ribbon and pencil under the ayah number. They were clear but looked old. Then the frame of the number, filled for a saved ayah and ringed for a note. It was quiet, but its meaning had to be learned.
- **Chosen, the owner's idea:** as in a printed book. A saved ayah is highlighted, one with a note has a wavy line under it, and an ayah can have both. The line was straight at first; the owner asked for a wavy one, which cannot be taken for a border between lines. The highlight is amber, because blue already means a chosen ayah or the one being recited. Both lie behind the letters, so nothing covers them.
- **A reciter who has no recording of an ayah:** pressing play only showed an error. Now the list of reciters opens for that ayah, with those who have it first, and the chosen one is started from there.
- **Tested:** 21 new checks, with six riwayat, two pages side by side, zoom and page 1, and the earlier tests again. Not on a real phone.

![Saved ayat highlighted, ayat with notes on a wavy line, and the list of reciters](pictures/kept-ayat.png)

## 32. Gathering the sources for the review

- **The question:** the pages come from one place, Islamweb. To find their mistakes we need sources that did not copy them.
- **A trap:** most mushafs of the rarer riwayat on the Internet Archive are the same Islamweb files under other names. Agreeing with them would have proved nothing.
- **Found:** a separate family of printed mushafs, usually with a second riwayah in the margin. They have the same 604 pages as ours, so each page can be put beside its own page.
- **Better than planned:** we had counted seven riwayat with a digital text. Qunbul has one too, though only in a copy, because the King Fahd Complex no longer lists it.
- **Books:** البدور الزاهرة and seven others, as text to search and mostly also as scans, so that a correction can point to the printed page.
- **Kept out of the repository:** the books belong to others. Only the list of them and a script that fetches them are here.

## 33. A correction changes one page

- **The problem:** a letter drawing's number was its place by how often it is used. Correcting one mark could change the order, and then all 604 pages of the file would be new.
- **Now:** the numbers are written down in `numbers.json` and stay as they are. A new drawing goes at the end.
- **Tested:** the file made with the list is the same, byte for byte, as before. Then one correction was left out on purpose: only its own page changed.

## 34. Looking for missing marks

- **How:** every word was compared with the same word in the other mushafs. A mark that all the others have, or that the mushaf itself writes everywhere else, is probably missing.
- **Found:** 626 places to correct, on 327 words. Most are one missing mark. A few are a wrong mark or a letter in the wrong place.
- **Checked with sources:** eight riwayat against the text of the King Fahd Complex by script, and twelve by eye against printed mushafs, line by line. All 626 agree with the source.
- **A trap:** the printed mushaf of Abu Jafar has Hafs in its lines and Abu Jafar in its margin. For those words the margin is the source.
- **Not errors after all:** about a dozen suspects were dropped, among them words whose mark was only stored with the next word.
- **Tried on a copy:** the 626 corrections change 583 pages and no other letter.
- **Word matches:** the drawn letters of 1.47 million matched words were compared with Hafs. 445 words had different letters. Each is a real difference in reading, or a word drawn joined or in two pieces. No match was wrong.
- **Nothing is changed yet:** the owner sees every correction beside its source first, and may refuse any.

## 35. A page to approve the corrections

- **What it is:** a private page that shows each word as it is now, as corrected, and beside its source. The owner approves or refuses each one, and can write a note.
- **The list:** all 626 are in `mushaf/letters_proposed.json`, with the riwayah, the page, the word and the source. Nothing uses the file until they are approved.
- **Mistakes on the page, found by the owner:**
  - The letters ran into each other. They were drawn at twice their size, because sizes and positions are stored in different units.
  - The pictures of Khalaf and Khallad cut the top off words such as جاءكم. The lines were placed from the page frame, which moves from scan to scan. Now they are placed from the ink. All 36 were cut again and looked at.
  - The list never seemed to end. Approved words now leave it, and a bar shows how many are left.
- **Not affected:** these were mistakes in the review page only. The mushafs and the corrections stayed the same.

## 36. Every mistake of the PDFs in one list

- **The owner asked** for everything wrong in the original PDFs to be written down in detail.
- **The list:** [836 places](pdf-mistakes.md), mushaf by mushaf, with the page, the line, the word, what is wrong and how we know. It also has what looked wrong but was right.
- **Kept in step:** `mushaf/mistakes.py` writes it from the lists the converter uses.

## 37. The first notes from the review

- **One of the 626 was wrong:** in Rawh 2:114 the sukun of «لهم» is printed. The PDF stores it with the next word, so the script called it missing. The owner saw it. It is off the list, and 625 are left.
- **The sukun went back to its word:** it was printed 3.4 points to the left, between «لهم» and «في». It now stands on its meem, as everywhere else on that page. Drawn alone, both words are now the same as in Hafs. Nothing else in the file changed.
- **The others were checked for the same thing:** a script looked beside each correction for a loose mark of the same kind, and the suspects were drawn and looked at. No other case.
- **Two more were wrong:** the owner asked what was being corrected in 3:184 of Ibn Dhakwan. Nothing: the fatha is printed there, and in 57:26 too, as a rare shape (6 places in all twenty mushafs) that the script did not know. Both are off the list, and 623 are left.
- **A better check:** every mark to be added was drawn over the ink already on the page. 14 places overlapped and were looked at. Apart from these two, only 5:68 was wrong, in Abu al-Harith and Khalaf al-Ashir: the small alef is missing, but it was put on top of the faa. The word now gets the room it needs, 4 points, taken evenly from the spaces of its line.
- **A word that could not be found:** the page gave only the Hafs ayah number, 89, where al-Bazzi has 88. Each word now has the page, the line and the ayah number of its own mushaf.
- **The word in its place:** each correction also shows its line from our mushaf with the line before and after, and the word marked. They are drawn from the mushaf file, not pictures.
- **The height of the fatha on «أ»:** the owner found it low in 3:73. It is the same in all 1,743 places compared in Ibn Wardan, on a third of the pages, so it stays as printed until our own mushaf has its own font.
- **Broken letters in the source text:** some marks and letters of the King Fahd words fell back to the phone's own font, because the fonts were older than the text. The fonts now match it.
- **Send for review:** a button appears once a note is written. It wakes Claude in the chat. The word shows “Being checked” until then, and changes or leaves the list by itself.

## 38. The first 113 corrections are in the app

- **The owner approved 113 corrections,** in al-Fatihah to an-Nisa. They moved from `letters_proposed.json` to `letters.json`, and the converter now applies them.
- **Checked:** only those words changed. Their word matches changed too, and no others did. All 113 were drawn by the app and looked at. The two app tests that were run pass.
- **A mark below the page:** in 4:74 of Abu al-Harith the missing kasra is on the last line, and the PDF cuts the page above it. That page is now 4 points taller. Two corrections of Khallad that still wait have the same problem and are ready for it.
- **A hole in a word:** in 2:5 of al-Susi, taking out the extra small alef left its space inside the word. Al-Duri has the same line with the same letters and no space there, so the space went to the gaps between the words.
- **Left:** 510 corrections wait for approval.

![Four of the corrected words, before and after](pictures/first-113.png)

## 39. Mistakes that most of the mushafs share

- **How it was found:** the owner asked "What?" about a damma in 4:92 of Warsh. It is printed twice, and the review page only marked it in colour. Every card now also says in words what is wrong. Checking those words showed one wrong correction.
- **The wrong one:** in 17:100, «لأمسكتم», the hamza needs a fatha. Only 7 of the 20 mushafs print it clearly there. The first search went by what most mushafs print, so it asked to remove the fatha from three of the right ones. It had not been approved or put in the app, and it is off the list.
- **A second search:** the 8 mushafs that have a King Fahd text were compared with it word by word, whatever the other mushafs print. Every doubtful place was looked at. The same words were then checked in the other 12.
- **67 more corrections,** in 12 words: the fatha of that hamza in 8:23, 17:75 and 17:100, an extra fatha in 33:67 in Hafs and four others, 12 extra maddas, and three single marks. A madda like those 12 is printed once in Qalun and left out in 558 other places.
- **Still open:** mistakes shared by most mushafs can remain in words that only the other 12 read differently, because there is no text of theirs to compare with.
- **Al-Duri is بالقصر:** the owner noticed a madda proposed in 6:113 of al-Duri from Abu Amr. The King Fahd text prints his riwayah with the longer madd, and ours has the short one. Four waiting corrections had taken that madda; now they add only the small alef. None of them was in the app.
- **A fatha inside a hamza:** the owner looked closely at 8:23 and saw that the hamza's fatha is not missing. The mark printed over «لأ» holds a shadda and two fathas, and the second one lands inside the hamza. So the mark is replaced with the one al-Asbahani's mushaf uses for the same letters, and the fatha goes above the hamza. This changed 47 of the 67, and added three in 17:100, where the fatha is printed twice: once above the hamza and once inside it.
- **A ya that joins badly:** in 16:96 of Khallad the owner saw a ya with the wrong drawing. It is the shape made to stand before ه, and here it stands before ج. Of its 10,206 uses, 4 are not before ه: this one, 2:98 of Khallad, and 5:107 of Ruways and Rawh. All four now use the usual ya. Rare letter joins were then looked for in all the mushafs, and no other wrong shape was found among those looked at.
- **Letters that did not meet well:** in 22:49 of Qunbul the new م was put in the space of the narrower م it replaced, so its joining line ran into the ك. The owner saw it. It now stands at its usual width. Then every corrected letter, the live ones too, was measured against the usual width of its shape, or looked at where the shape is too rare to measure. Two more had a hairline gap, 6:114 of al-Asbahani and 5:107 of Ruways, and both are closed.
- **Then:** 580 corrections waited for approval.

## 40. Every correction is approved and in the app

- **The owner went through all 398 cards** and approved the 580 corrections on them. With the first 113 that makes 693, in all twenty mushafs. None is waiting.
- **Two questions on the way:** «جزاء» in 39:34 is written with ؤا in Warsh, al-Asbahani and the two narrators of Abu Ja'far, and with ء in the others. The first mushafs differed in this word, and Abu Dawud calls both good, so nothing changed. In 92:15 of al-Susi the owner thought of taqlil. It is there only when stopping; joined with «الذي» it is a plain fatha. The end of that word was still red, the colour of taqlil, there and in 87:11 and 92:17. It is black now, like the King Fahd text.
- **Marks printed twice:** the PDFs print some marks two or three times in the same place, to look bolder. Taking out one copy left the others. This was so in 10 words, one of them (2:223 of Qunbul) already live, with both the wrong fatha and the right damma. All copies are out, and the converter now stops if one is left.
- **Letters with no room:** in 6 places the small ya or waw, or the wider م, ran into the next word. The review cards show a word alone, so they could not show it. It was seen because the app read the two words as one. The line now gives the letter its room from the spaces between the words.
- **Checked:** only the listed words changed in the mushafs. The changed pages were drawn again and compared with the PDFs, every added letter was measured against its neighbours, and all 580 words were drawn by the app and looked at. The word matches changed only for these words and three neighbours that used to be read together with them. The two app tests that were run pass. It has not been tried on a real phone.

![Four of the corrected words, before and after](pictures/all-693.png)

## 41. Search covers every riwayah

- **The problem:** seven riwayat have a published text. The other thirteen were searched in the text of Hafs, with a notice that said so. «إبراهام» in Hisham found 12 ayat, as a near spelling only.
- **Looked for first:** an open text of the others, on GitHub and the web. There is none. What exists covers al-Fatihah and the last juz, or lists differences only.
- **Chosen:** read the letters from the mushaf pages. The plan was to change the nearest text by lists of differences, but the page already says what each riwayah reads. Every letter drawing in our file has a number, 964 in use, and the seven texts show which letters each number draws. The table is `mushaf/shape_letters.json`, and `mushaf/page_letters.py` reads the words with it. Where the letters are those of a published text, that text is used. The result is for searching only and is never shown: every result is still drawn from the mushaf.
- **What went wrong:**
  - The first comparison was too loose. It took a small alef over a dotless yaa for a yaa, so 17 of Hisham's 33 «إبراهام» were lost, and so was «مولاها» of Ibn Amir in 2:148. A last ي and ى, and ة and ه, were also counted as the same, which hid places like «لقضى» 10:11, «قضي» 39:42, «تري» 37:102 and «نعمة» 31:20.
  - A few rare drawings had the wrong letter. The noon of Yaqub's «نقضي» in 20:114 was taken for a yaa. After that, the whole table was drawn and checked by eye.
- **Checked:**
  - Qunbul has a King Fahd text that we do not use here. His words, read from his pages, were compared with it: 77,433 words and no difference in letters.
  - Six of the published riwayat were read from their pages without their own text. The words that came out different, of about 77,430 each: Qalun 51, Warsh 24, Duri 11, Susi 9, Bazzi 1, Shubah 1. Those looked at are mostly other spellings of the same word and words written joined.
  - The words that differ from Hafs were read through against the known qiraat.
- **Result:** search and the filter for differences work in all twenty mushafs. Riwayat differ from each other in letters in 685 places. The index grew by 5 KB, to 219 KB. Results from other riwayat now name the readers together, like the word cards: «حمزة، الكسائي، خلف العاشر».
- **Found on the way:** ten more misprints in the PDFs. In five a letter is wrong or missing, like Hisham and Ibn Dhakwan 2:177 without the و of «والمغرب». In five words of al-Asbahani the small alef is missing. They wait for the owner, and nothing on the pages changed.
- **Tested** in a desktop browser at phone size, not on a real phone. Typing each difference of each riwayah finds its place.

![Searching for Ibraham in Hisham, before and after](pictures/41-search-every-riwayah.webp)

## 42. The ten misprints are corrected

- **The owner approved all ten.** They are in `mushaf/letters.json` with the reason for each, and in the list of [mistakes in the PDFs](pdf-mistakes.md), which now has 916 places.
- **What they are:** «المغرب» without its و in 2:177, in Hisham and Ibn Dhakwan. A wrong first letter in 20:133 of Khallad and 30:11 of Rawh, and ن for ي in 48:10 of Ruways. The small alef missing in five words of al-Asbahani: 12:99, 13:19, 20:38, 20:73 and 40:34.
- **Why stage 7 missed them:** these six mushafs have no published text that every word could be compared with. Reading the letters of every word made that comparison possible.
- **The kasra of the same word:** Hisham and Ibn Dhakwan print it a little to the left under the ب. That is not a mistake, but the app took the word for a different one. The owner asked to put it where the other mushafs have it. It is listed apart and not counted as a mistake.
- **Room for the و:** its line was already full, so about 6 points are taken evenly from the spaces between the words. The ends of the line stay in place.
- **Checked:** the new file was compared with the old one on all 604 pages of the twenty mushafs. Only these ten places and the two kasras changed. The nine pages were also compared with the PDFs, and the lines were drawn and looked at. The app tests that were run pass. It has not been tried on a real phone.

![Three of the lines, before and after](pictures/42-ten-misprints.png)

## 43. Our own mushaf begins: how much the pages jump, and an open font

- **How much moves today:** the page and line of every word were read in all twenty mushafs and compared with Hafs, for about 77,400 words. Only 59 to 125 words sit on another page. But 4,153 (Shubah) to 16,615 (al-Asbahani) sit on another line, nearly always the next one. That is what jumps when the riwayah is switched, and what one fixed layout will stop.
- **The letters:** the owner loves the first Madinah mushaf, but its rights belong to the King Fahd Complex. The [DigitalKhatt](https://github.com/DigitalKhatt/oldmadinafont) project has drawn an open font after the old Madinah mushaf. Its licence, the SIL Open Font License 1.1, allows including it and changing it.
- **Tried:** page 24 of Hafs, with the line breaks of the 1405 AH mushaf, set next to the scan. The letters are very close, and all 15 lines fit. The font can also stretch its letters to fill a line, as a calligrapher does.
- **What went wrong:** the published digital text of Hafs follows a newer edition. Its line breaks and some of its stop signs differ from the 1405 AH mushaf, so the breaks of this page were moved by hand.
- **What is missing:** the font has every character that the published texts of Hafs and Shubah use. For Qalun, Warsh, al-Bazzi, al-Duri and as-Susi, 19 characters are missing. Some may only be another way of writing a letter that is there.
- Nothing in the app has changed yet.

## 44. The first pages of our own mushaf

- **A rule first:** the owner's favourite mushaf is an inspiration. Nothing is copied or traced from it.
- **Tried:** pages 8 to 15 in Hafs and Shubah, with the 120 line breaks of the 1405 AH mushaf, read from a scan by eye and checked against the words. Pages 1 to 7 were left out because no word there differs between the two.
- **Nothing jumps:** each word has one place, as wide as its widest form. Of 1,054 words, ayah numbers and signs, only 8 change when the riwayah is switched. The places of all the others were compared on three screen sizes, and none moved.
- **Colours:** the letters that differ in Shubah are magenta, or blue where a letter is merged into the next, as in the present mushafs.
- **Filling the lines:** at first the spaces between words reached 1.3 times the size of the letters. Now the last letters of words grow long, then joins inside words. The widest space is 0.75, in one line, and 0.45 in the rest.
- **What went wrong:** short words such as «من» were made long, which the favourite mushaf does not do. A long tanween touched the line below. In «وميكـٰٓئيل», which the font does not know, the small alef and madda ran into the ك. All are fixed, the last by hand.
- **Checked:** 663 different words were drawn, and none has a mark that lies on a letter or another mark. Not tried on a real phone, and not yet reviewed as a mushaf.
- The words come from the published texts of the King Fahd Complex, which are not in this repository.

![Page 15 in Hafs and in Shubah](pictures/44-own-mushaf-trial.png)

## 45. Filling the lines as a calligrapher does

- **The owner saw it at once:** the long letters of the first trial looked strange. Page 14 was put next to the favourite mushaf, line by line.
- **What was wrong:** only the first letter of a join was made longer, which left a hard step in it. One join was pulled far, where the calligrapher makes many a little longer. The fatha grew into a long slash. The spaces were wide. And the wide ك, which fills most of the lines in the favourite mushaf, was never used.
- **Chosen:** the font has its own rules for all this, in its source files. Our script now follows the main ones: both letters of a join grow together, and the fatha stays small. A line first gets one or two long last letters, then a wide ك if it has room, then small steps shared by all its joins.
- **Result:** the space between words was up to 1.15 times the size of the letters before filling, and is now 0.14 at most. In the first trial it was 0.75 after filling. The letters are about 5% larger.
- **Words that touched:** with narrow spaces, 16 pairs of words ran into each other. Spaces are now measured from ink to ink, and none touch. One sukun on the stem of a ط was raised.
- **Checked:** still only 8 of 1,054 items change between Hafs and Shubah, and nothing else moves. Not tried on a real phone.

![Three lines of page 14, before and after](pictures/45-filling-lines.png)

## 46. A ك for every line

- **The owner's remark:** in the original every letter has many shapes, one for each case, while our ك only repeats.
- **Counted by eye on pages 8 to 15:** the calligrapher widens 30 of 131 ك, each to its own width. We widened 59, nearly all to the same width.
- **Why:** the finished font file has one width for the body of the wide ك. In the font's source it can be changed, so our script now does the same: the head stays as it is, and the long strokes under it grow or shrink.
- **Now:** 32 are wide, in 19 widths. Only a loose line gets one, and it takes the width that the line needs. It can also come before ا and ل, as in «كلوا», which was blocked before.
- **Other letters:** the 14 letters with the most shapes have 195 in the font. These eight pages use 118 of them, chosen by the letters around them.
- **Checked:** no words touch, and nothing moves between Hafs and Shubah but the 8 words that differ. Not tried on a real phone.

## 47. Every word in its place

- **The owner's request:** words and letters should stand where they stand in the favourite mushaf, and take the same room.
- **Measured:** the place and width of all 1,054 words and signs on pages 8 to 15 were read from the scan by a script. 12 words were read wrongly and corrected by eye.
- **Found on the way:** our letters were about 12% too large for the line, so many words could not fit. The lines were also too close together.
- **Chosen:** each word is now fitted to the room he gave it, and so is each joined part of a word. The 30 wide ك are in the same words as his.
- **What went wrong:** moving each joined part to its exact place opened gaps inside words, because some joins of the font cannot grow. Now the parts stay together and the word stands in the middle of its room.
- **Result:** half of the words are within 0.07 of the letter size of his width, and nine of ten within 0.17.
- **Checked:** no words or lines touch, and only the 8 words that differ change between Hafs and Shubah. Not tried on a real phone.
- **Rights:** the letters are still those of the open font. The King Fahd Complex [allows free use](https://qurancomplex.gov.sa/mushaf-printing) of its digital mushaf in programs and websites. Its page does not mention changing it, and does not speak of the first edition of 1405 AH. Until that is clear, the measured places stay out of this repository.

![Three lines of page 14, before and after](pictures/47-word-places.png)

## 48. A trial with the calligrapher's own letters

- **The owner's decision:** stop reshaping the open font, and copy the first edition (1405 AH) itself.
- **A better scan:** ours had 759 by 1,100 dots for a whole page, and its letters came out wobbly. Another copy online has 1,654 by 2,782 and is clean black on white. Its editor moved the words slightly apart and drew other ayah frames.
- **Made:** pages 8 to 15 traced into sharp shapes. For Shubah, the 8 words that differ were put together only from strokes on the same eight pages: a hamza from one word, two dots from another.
- **Checked:** every page against its scan. Over about 450,000 dots of ink on each page, at most 3 are more than one dot away. No added mark touches another. Not tried on a real phone, and the 8 words still need the owner's review.
- **Kept private:** the pages, the scan and the shapes are not in this repository, nor in the app, until the rights of the 1405 AH edition are settled.

## 49. Back to the printed places

- **The problem:** the editor of the sharp scan had moved words, letters and marks, and replaced the ayah frames. A clearer copy, but no longer the printed page.
- **Words first:** a script divided the eight pages into words, each with its own marks. Every piece of ink belongs to exactly one word.
- **Then their places:** each word was matched against the older colour scan of the print. The two agree at about 0.96 of 1. Where a word matched badly, its joined parts were placed one by one, then single marks and the small ۥ and ۦ.
- **What went wrong:** the first round hid one small ۥ under the next word, and a fatha jumped onto the place of its neighbour. Now printed ink that we leave uncovered is counted as a mistake. About 70 spots were left at first; after the fixes, 3 on two pages, all slivers at the edge of a letter.
- **The ayah frame:** the 53 frames on these pages, each only 36 dots wide, were laid over each other and averaged. The result is sharper than any one of them.
- **Checked:** words touch in only one place, by a few dots. Nothing moves between Hafs and Shubah except the 8 words. Not tried on a real phone.
- **Warsh, counted:** 570 of the 998 words on these pages are written differently in the published texts. Most of that is only the shape of the signs, such as a round sukun. With the same signs as Hafs, 208 remain.

## 50. The whole Quran, in every riwayah

- **Goal:** all 604 pages of the private trial, for all 20 riwayat. Hafs is the calligrapher's own page. In the others, every word that differs is put together from his own strokes, and our app's pages decide which words differ and how.
- **Size of it:** 128,996 changed words, 105,310 changed lines. For 156 of them he never wrote the needed letters alone, so they were joined from pieces of other words. The first joins doubled a letter in one word and gave some words the wrong last letter. Those were found by eye and redone.
- **Words in the wrong place:** a test page showed a word floating above its line. Counting ayat and words had not caught it, since nothing was missing. So each word was compared with the print after taking away the ink of every other word. Of 88,353 pieces, 89 pages had one or more that did not sit on its own ink. The opposite test, printed ink that no word covers, found one missing word and 21 ayah frames beside their place. All were put right.
- **Checked:** by script in the trial app, on every page of every riwayah: the ayah count, the ayah ends and the words that can be chosen. All 20 agree with our app. By eye: about 25 pages, on phone, half screen and desktop, light and dark.
- **Not checked:** the other pages by eye, and real phones. Lines with many long words are squeezed: 742 in all, 231 of them by more than 5%, and the worst by 13%. A few basmalas sit slightly off the print.
- **Kept private:** the pages are in a private test copy of the app. Only the programs are on GitHub, in the branch `own-mushaf`, without the letters, scans or places.

## 51. The trial, put right

- **Seen:** signs of one word lay on the next word in about 1,800 of the 105,310 changed lines. The width of a word did not count a hamza or small letter at its end, nor the small red و after «هم» and «كم».
- **Now:** both count, and a sign moves the next word a little when it must. A script that compares every pair of neighbours on every line finds 47 lines where something still touches, and 10 in Hafs, most of them where ayah frames stand as close in print.
- **Squeezed lines:** spaces close first, and a full line may grow a little into the margin. Lines squeezed by more than 5% went from 231 to 19, and the worst from 13% to 8%.
- **Basmalas:** each of the 111 was fitted to its own print. Four of them took the drawing of a neighbouring page, since their own was poor in the source.
- **Seen by the owner on a phone:** on the decorated first two pages the text was tiny. The trial stores a word with its place inside its shape, and the rule that sizes these pages read every line as much too wide. It now measures the ink itself, and the text fills the window.
- **Checked:** by script, every page of all 20 riwayat again: ayah counts, ayah ends, words. By eye, 32 more pages, each in a different place, 57 in all. The trial opens on the owner's phone, and in a test that blocks outside requests.
- **Not checked then:** the other 547 pages by eye. They were looked at in §53.
- **Next, the owner's decision:** our own font, drawn by us, not built on any other font. Each letter form is drawn once, and pages keep only which form stands where. That should also make the mushaf smaller than the 67 MB of the trial, where every page carries its own shapes.

## 52. Our own font: the pen and the first letters

- **Problem:** the owner wants a font that is ours, not one built on another font.
- **Chosen:** a reed pen in code. A letter is stored as the path of the pen, its width and its angle, measured in dots as calligraphers do, and the program works out the ink. No other font or scan is used. A correction is a move of the pen, and a wider form of a letter will be the same letter with a longer path.
- **What went wrong:** the first nib was a plain rectangle. It left hard corners at the foot of every bowl, and the letters were too heavy. A nib worn round at its corners, 14% narrower, that turns as the bowl rises, fixed both.
- **Now:** 19 letters standing alone, from 218 pen positions in all. They are a first draft.
- **Size:** the 604 pages of Hafs hold about 650,000 strokes. If each page keeps only which stroke and where, in about four bytes, that is an estimated 2.6 MB. The trial of all riwayat is 67 MB. Not built yet.
- **Checked:** by eye only, on one sheet. No joined letters, marks or words yet.

![The first 19 letters of our font](pictures/52-pen.png)

## 53. Every page looked at, and the letters that lay on each other

- **Problem:** the trial of section 51 had passed its tests, but only 57 of the 604 pages had been looked at by eye.
- **Tried:** all 604 pages were looked at, 18 to a sheet, each page in one riwayah, the riwayat taking turns. At that size a large fault shows and a tiny one can hide.
- **What went wrong:** some words had letters pushed onto each other. The earlier test compared only neighbouring words, so it never saw this. A new test compares every word with itself, in all 20 riwayat.
  - The step that closes a gap after a dropped hamza trusted the names given to the letters. Where two letters had each other's name, it pulled one over the other.
  - In 4 words the old letters stayed under the new ones.
  - Some letters are drawn as two pieces in the print. In 6 words one piece was left behind, so a ل or an alif was missing.
  - Our app's own pages draw a few signs twice on one spot. 18 words had taken both.
- **Chosen:** a gap closes only as far as nothing touches, and the two pieces of a letter travel together. Dots of letters that did not move went back to their place in the print, and a pause sign that sat on a vowel was lifted above it (279 places).
- **Measured:** drawn words with a large overlap went from 155 to 7. The 7 are signs touching a letter or another sign. All 20 riwayat still pass the count of ayat and words.
- **Not checked then:** each page had been seen in one riwayah only, before these fixes. The second look is in section 54.

## 54. A second look, and can the moves be predicted?

- **Problem:** two questions were open. Did the repairs of section 53 leave anything behind? And the sharp scan has its words in other places than the print: is there a pattern, so that the places could be calculated?
- **The pattern, measured** on 602 pages and 77,375 words, in dots of a page 759 dots wide. Each word's place was guessed from the others and compared with its real place.

| Guessed from | Up and down: half are within | Sideways: half are within | Sideways: within 1 dot |
|---|---|---|---|
| One rule for the page | 0.65 | 2.07 | 26% |
| Its line | 0.47 | 1.23 | 42% |
| Its two neighbours | 0.46 | 0.70 | 63% |

- **Chosen:** up and down can be predicted, sideways cannot, because words were moved one by one. So every word's place was measured on the print, on all 604 pages, and nothing was guessed.
- **The second look:** all 604 pages again, each in another riwayah than the first time. It found only two faults, on pages 416 and 495. But each fault led to a test for its kind, and the tests found many more that the eye had passed over.
- **What went wrong,** counted in drawn words. A word drawn the same way in several riwayat counts once.
  - In 228, the small alif had gone together with its madd.
  - In 70, a hamza that is one stroke with its alif stayed where the riwayah has none.
  - In 526, the two lines of a tanwin had moved by different amounts. In the worst they became one thick line that reads as a plain vowel.
  - 553 had a sign lying on another sign.
  - In 62, the small meem was a plain oval.
  - In a few, half of an old tanwin stood beside the new vowel.
  - Colours sat on the wrong letter where two letters share a stroke or one is drawn inside the other (over 800).
  - The number 14 on page 552 had lost a digit, in every riwayah. The earlier test counted the circles, not the digits.
- **Chosen:** a word that is whole and only the calligrapher's own keeps every sign exactly where he wrote it (7,014 drawn words). Elsewhere a sign moves off another by the least that clears it. The small meem is his own.
- **Measured:** places where signs lie on signs went from 697 to 4. Words with any overlap went from 1,931 to 891, nearly all slight. All 6,233 ayah numbers read from the print have the right digits. All 20 riwayat pass the count of ayat and words.
- **Learned:** looking finds the kind of fault, a test finds all of that kind. Looking alone missed the lost digit twice.
- **Checked by eye after the repairs:** about 700 repaired words and 20 whole pages. The rest is in section 55.
- No picture here: it would show the traced letters, which stay private.

## 55. A third look at all 604 pages

- **Problem:** after the repairs of section 54 nobody had looked at all the pages again, and the trial had not been tried on a phone screen.
- **Tried:** all 604 pages once more, in mixed riwayat. It looked clean, with three odd spots on pages 264, 364 and 139. Following the first two led to real faults, some of them serious.
- **What was wrong**
  - Four words read in the wrong order or had a stray piece, on pages 15, 262, 264 and 550. Our own pages break those words over two lines, and the program had joined the pieces by their place on the line.
  - In Warsh and al-Asbahani an alif whose hamza is dropped was sometimes borrowed from a word where the hamza is one stroke with the alif, so the hamza still showed: 48 drawn words. The earlier repair covered only alifs that had stayed in their own word.
  - The small coloured bar that stands for a dropped hamza was missing in 355 drawn words. An early step had thrown it away as a piece too low to be a letter.
  - The short line on such an alif crossed it, or sat on its left. It now starts at the alif and goes out to its right, as on our pages.
  - In two words of the print, two strokes had each other's name, or a hamza had the name of a letter (pages 103 and 360). One word had a waw too many (455). Five tanwins had one line instead of two. Three riwayat had lost a kasra on page 552.
- **Chosen:** each fault became a test over all 128,983 drawn words: every sign of our page is there or is part of a letter's stroke, no lone alif has a hamza our page lacks, every letter has the size and height of its kind, letters come in order, and no piece of our page is left out. What the tests still list was looked at, one sample of each kind, and is right.
- **Measured:** all 20 riwayat pass the count of ayat and words. Signs lying on signs: 3 places.
- **Tried on a pretended phone,** not a real one: a desktop browser with the screen size, sharpness and touch of a Pixel 5, a Galaxy S9+ and a Galaxy tablet. Eight pages, seven swipes, holding and sliding on the mushaf button, and a tour of all riwayat on one page: no errors, and the slowest change of riwayah took 42 ms on that computer. A real phone is still to be tried.
- **Learned:** the eye passed over words in the wrong order three times, because every letter looked right. Comparing with our own page, word by word, is what finds such faults.
- **Found in our own app on the way:** Hisham's page 550 has a stray «لا» at the start of a line. It is in the published PDF. It waits for the owner's word, like every change to the text.
- No picture, for the same reason as in section 54.

## 56. A stray «لا» in Hisham's mushaf

- **Problem:** page 550 of Hisham began a line with a small «لا» that is not part of 60:10. It is in the published PDF. The app showed it too.
- **What it is:** its drawing is used nowhere else in the twenty mushafs.
- **Chosen:** with the owner's approval the converter takes it out, and the line is spread to fill its width again, as the lines around it do. It is in `mushaf/letters.json` and in the [list of mistakes](pdf-mistakes.md), now 919 places.
- **Measured:** the old and new mushaf files were compared on all 604 pages of all 20 mushafs. Only this line differs, by one shape. Ayat and search came out the same. In the list of matched words the ayah no longer needs its special entry.
- **Found on the way:** 18 mushafs have a pause sign ج before these words. Hisham's and Khalaf's did not. Printed mushafs of Hisham and of Khalaf have it, and so do two King Fahd mushafs of Hafs. With the owner's approval it was added to both, the words of the line moving a little closer to make room. Again only those two lines changed.

![The line before and after](pictures/56-stray-la.png)

## 57. Our own font: a real pen

- **Problem:** the owner looked at the first letters and said they are a beginner's naskh. They were right: flat heads, bent bowls, and a pen that did not behave like one.
- **Tried:** five letters again, with the proportions of the 1405 mushaf. They looked much closer, but the owner saw at once that they were painted with a brush. The thickness had been set by hand at every point.
- **Chosen:** a chisel pen. The nib is a flat edge of one width at one angle, and nobody sets the thickness: it comes from the direction of the movement. The hand may turn the pen, as calligraphers do, to finish a tail on the corner of the nib.
- **Measured:** the thickness of the ink against the direction of the stroke, at 81,021 places on 4 pages of that mushaf. Strokes are thickest, 0.8 dots, at about 150 degrees and thinnest, 0.45 dots, at about 75. That is what a flat nib at 70 degrees leaves, 0.7 dots wide and 0.3 thick, with a mean error of 0.05. Ours is 0.8 by 0.24 at 68 degrees.
- **What came by itself:** the slanting cuts at both ends of the alif and the thin rise at the end of the baa. They were never drawn.
- **Now:** all the letters standing alone, 32 forms. This replaces the 19 letters of section 52.
- **Not done:** joined forms, marks, and how soft the edges should be. Checked by eye only.

![All the letters standing alone, and the name of the app](pictures/57-chisel-pen.png)

## 58. Our own font: a lesson in naskh

- **Problem:** the pen of section 57 was right, but the hand was not. The owner said: look at a lesson in naskh.
- **Read:** the beginners' copybook of Alkhattat, from the copybook of the calligrapher Mukhtar Alam. It shows the order of the strokes and measures almost every letter in dots.
- **What we had wrong:**
  - The tails of raa, waw, meem, taa, ain and haa were cut off square. They are written with the corner of the nib, and end in a point.
  - The alif was a ruler. It is a leaf: a point at both ends, full in the middle, five dots tall.
  - The dot was a leaning square. It stands on its corner.
  - The heads of faa, qaf and waw were open. A dot is pressed inside them.
- **Chosen:** the pen in the program can now be lifted: each point of a stroke may say how much of the nib still touches the paper. All 32 letters were written again with it.
- **Went wrong:** the first bowls of seen, sad and noon were narrow and pointed underneath, and the stem of lam-alif shook, because two of its points were in the wrong order.
- **Not done:** joined forms, marks, and how soft the edges should be. Checked by eye only.

![The same letters, now with the corner of the pen](pictures/58-pen-corner.png)

## 59. Credits in the app

- **Problem:** About had one line of credit, for the pages and two fonts. Most of the people whose work is in the app were named only in a licence file.
- **Chosen:** a list under About in settings, closed until it is tapped: pages, fonts, tafsirs, translations, the qiraat book, recitations, ayah times and icons. Each row opens its source.
- **Missed at first:** the calligraphy of the surah headings, from quran.com. Found by comparing the list with everything the build puts in.
- **Later:** when our own mushaf comes into the app, the list will name the calligrapher Uthman Taha, whose handwriting it starts from.
- **Tested:** in a desktop browser at phone size in both languages, and on a wide short window. Not on a real phone.

![The credits, in Arabic and English](pictures/59-credits.png)

## 60. Our own mushaf in the app

- **Problem:** the printed pages are good, but they are not ours, and each riwayah divides its lines its own way. The owner wanted a mushaf written in our own hand, as a second choice beside the printed one.
- **How it is written:** the pen learned the movements of a handwritten mushaf, that of the calligrapher Uthman Taha, then wrote every page again with its own pen and proportions. Every word of all 604 pages has its own shape, as in handwriting. The words stand where they stand in his pages. It is based on his handwriting, and the credits say so.
- **Went wrong, and mended:**
  - Five words were missing from the first version.
  - 263 words had a mark under the wrong name.
  - Where ink touches in the print, a fatha could be taken for part of a letter, half of a double damma was lost, or a dot went astray. The 275 doubtful words left at the end were looked at one by one, and 293 pages were written again.
- **In the app:** settings have "Mushaf hand", printed or ours, and two thicknesses. Medium is the light pen with a thin line around it, so it needs no second download. The printed pages stay the default, and ours is downloaded only when chosen.
- **Simple trick:** to the app, a word of ours is one big letter on the same kind of page. So choosing a word, tafsir, search, recitation and decorations use the code they already had.
- **Found on the way:** our pages turn at another ayah than the printed ones in a few places, mostly in the last surahs, so each has its own list.
- **Checked:** all 6,236 ayat have the same number of words as the printed Hafs, in the right order on every line, and every piece was compared with the ink it was written from. That last check found about 45 more words to mend: a doubled damma, a hamza and damma under each other's names, a final letter replaced by a dot, and the number of the first ayah of al-Baqarah on the wrong side. Tried in a desktop browser: phone, half and wide screens, dark page, decorations, choosing a word and an ayah, and opening it offline.
- **Not done:** the other riwayat, and a review of every page by someone qualified. It is marked as a trial in settings. Not tried on a real phone.

![Page 300 in our own hand](pictures/60-our-hand.png)

## 61. Turquoise: an opening, headings and ayah numbers of our own

- **Request:** decoration for our mushaf, inspired by the first Madinah mushaf: only the first two pages, the surah headings and the ayah numbers.
- **First try:** it also had side borders and bars above and below. That was more than was asked, so they were taken out. Every other page keeps the plain margins.
- **Taken as inspiration:** lapis and turquoise fields under small white flowers, gold outlines, a row of pointed arches, a domed plaque with the name. **Ours:** every shape, the plan that fits a phone, and the riwayah and page in the lower plaque. Nothing was traced, and it is all drawn by code.
- **Ayah numbers:** a turquoise ring between gold lines with a bud above and below. This works in our own mushaf. The printed mushafs keep the markers of their print, in gold.
- **What went wrong:** the first flowers looked like wallpaper, so they now grow on scrolls that run into each other. The headings were flat gold, and now carry the same flowers. On wide screens the plaque ran over the border.
- **Speed:** the first page took 449 ms to draw on the test computer. The pattern repeats, so each piece is now drawn once and placed again: 116 ms.
- **Where:** settings, as a sixth style. Our own mushaf opens in it, as the owner asked, and the printed mushafs stay plain. Each of the two remembers its own style.
- **Tested:** in a desktop browser at phone, wide and half-height sizes, white, sepia and dark, with a printed mushaf too. Not on a real phone.

![Our mushaf in turquoise: Al-Fatihah, the last page, and the start of Al Imran](pictures/61-firuzi.png)

## 62. Our mushaf, 38% smaller, with nothing lost

- **Problem:** our mushaf took 23.3 MB, because every word has its own outline. The request was to make it smaller without losing any quality at all.
- **Idea:** general packers see only numbers. But an outline is a chain of curves, and we know its rules. We measured them: a curve leaves within about 2 degrees of where the last one arrived, and the line between its two handles runs along its chord to within half a step. So each number is stored as its distance from a good guess.
- **First try:** mixing many small predictions, as the strongest packers do. 39% smaller, but about 0.2 seconds a page on the test computer and far more on a phone, with tables too large to send.
- **Chosen:** decision trees grown from our own pages, which pick the chances for each number. As tight, and about ten times faster. The trees take 0.34 MB of the file.
- **Result:** 23.3 MB became **14.4 MB**. All 604 pages were read back and are the same, byte for byte.
- **Phones:** unpacking runs beside the app, not in it, so turning pages is as smooth as before, measured with the processor slowed six times.
- **Tested:** 16 pages drawn by the old and the new app give the same picture, dot for dot. Choosing words and opening offline work. In a desktop browser, not on a real phone.

## 63. Nearly half the curves were repeats

- **Two questions from the owner:** can the curves be simpler without losing quality, and are there really no identical words?
- **Simpler curves:** we looked for the fewest curves that follow the same line. Allowed to move by 0.08 of a letter unit or more, square dots turned round. Allowed only 0.04, every shape held, but the file shrank by just 7%. Not used: the repeats below save more and change nothing.
- **Words:** all 77,432 are different. Among 1,500 picked at random, the closest pair is still a tenth of a dot apart, and the typical word and its closest twin differ by more than half a dot.
- **Small marks:** here we had been wrong. Dots, vowels and other small shapes repeat exactly: 9,591 shapes stand in 515,000 places, and they hold 48% of all curves.
- **Chosen:** each worthwhile shape is kept once, and a page only says which one stands where. Nothing is merged because it is similar, only because it is the same.
- **Result:** 14.4 MB became **12.1 MB**, from 23.3 MB at first. That is 48% smaller, and all 604 pages still come back byte for byte.

![Words with their closest twins, laid over each other: none are the same](pictures/63-twins.png)

## Numbers for posts

| | |
|---|---|
| Riwayat | 20 names of narrators, plus a second way of Warsh, in 20 mushafs |
| PDFs | about 95 MB |
| Mushaf file | about 9 MB |
| Our own mushaf | 604 pages in Hafs, 12.1 MB (23.3 MB before packing) |
| Different letter drawings | 994 |
| Letters placed on pages | about 12.6 million |
| Misprinted ayah numbers corrected | 190 |
| Marks put back on their word | 1 |
| Stray dots removed | 5 |
| Fathas printed over an imala removed | 4 |
| Misprinted vowels corrected | 2 |
| Ayah markers moved | 4 |
| Missing words put in | 2 |
| Misprinted words replaced | 1 |
| Tafsirs and translations | 10, about 22 MB, each optional |
| Words matched across the mushafs | about 1.55 million; 111 left out |
| Words drawn alike in all 20 mushafs | 51,272 of 77,432 |
| Marks and letters corrected in stages 7 and 7.5, and after | 706 |
| Riwayat that search covers | all, from 7 published texts and 13 read from the pages |
| Recitations | 321, of which 314 can be followed ayah by ayah |

## What is not proven yet

- Automatic tests run in a desktop browser at phone sizes, not on real phones.
- The full review against published mushafs is stage 7 of the [plan](plan.md).
