# Web app (PWA)

The whole reader as a web app that installs to the home screen and works offline. It is also the design reference for the Android app: same screens, sizes, colours and motion.

## Decisions

- **Mushaf button.** Hold and slide: the names follow the finger, and letting go chooses. Tap: the same list stays open and scrolls; tap a name, the button or the page to choose. Same look and motion for both.
- **Page behind the list.** It changes instantly with every name, and the page itself never moves. A delay was tried and felt worse.
- **Known, left for later:** the mushafs were printed with different line spacing, so lines shift a little between riwayat. A shared line grid would fix most of it; a check of all 12,080 pages showed the lines separate cleanly.
- **Its icon** is half mushaf, half list, with the list starting from the right.
- **Icons.** [Phosphor](https://phosphoricons.com) regular (MIT licence), 22 px in the bars and 24 px in the 48 px mushaf button. Every touch area is 48 px. Our own icon is drawn on Phosphor's grid, and the list icon is mirrored in Arabic.
- **Colours.** Four papers (white, sepia, dark, black), black ink and one lapis blue accent. No green background.
- **Decoration.** Six styles in settings. The printed mushafs start plain and our own starts in turquoise; each remembers its own choice. They are drawn by `deco.js`, which `build.py` puts inside `app.js`. Bands hold the surah, juz, riwayah and page, so the app's own bars are hidden. The turquoise style has no bands: it decorates only the first two pages, the headings and the ayah numbers of our own mushaf. Headings only push lines apart. The first two pages follow the plan of a printed opening, and their scenery is drawn once and kept.
- **Fonts.** King Fahd Complex Uthmanic Hafs for names of surahs and riwayat, Readex Pro for everything else, drawn at 76% because it is large for its size. Headings use the surah calligraphy of quran.com.
- **Shapes.** Flat paper, thin lines, ayah markers as surah numbers. No floating cards, gradients or glass effects.
- **Motion.** Springs that a finger can catch at any moment. Panels and bars glide without bounce: about 0.55 s to open a panel, 0.35 s to close it. Turned off when the phone asks for reduced motion.
- **Every window size.** Text is never squeezed. If the whole page would be too small, it fills the width and scrolls. Wide windows show two facing pages. When the page needs the full height, the button hides while reading and comes back with the bars on a tap. Its corner still answers a hold or swipe while it is hidden.
- **Language.** English on English phones, Arabic on all others, until one is picked in settings; the choice is saved. All interface text follows it, including riwayah names. The English surah list also shows the Arabic names.
- **No comparison screen.**

## Ayat

- **Hold a word** to choose it, or an ayah number to choose the ayah. The button in the pop-up changes between the word and its ayah. A small pop-up beside it has bookmark and share. It stands above the ayah, or below when there is no room, and does not repeat the surah and number, which the page already shows. A tap anywhere closes it, and a hold on another ayah moves it.
- **Switching riwayah keeps the ayah.** The place is stored as a position in Hafs numbering (`v`), so the right ayah is found even when its number, start or end differs.
- **Tafsir and translations:** `read.js`, which `build.py` puts inside `app.js`. `shared/texts.json` lists the texts and the fingerprint of every piece. The service worker does not handle them: `read.js` downloads only what the reader chose, the open ayah first, checks each piece, and keeps it in its own cache, `texts`.
- **Words:** `words.js`. A word is a place in the mushaf it was chosen in, and `shared/words.json`, made by `mushaf/words.py`, gives its Hafs word, its place in the other mushafs, and which of them draw it alike. Meaning, grammar, form and qiraat notes are one more text, `words`, downloaded when the reader asks. A word without a match has no notes; it is never guessed.
- **Listening:** `listen.js`. `shared/reciters.json`, made by `mushaf/reciters.py`, lists the recordings. The voice moves through places in the Hafs count, like everything else, and lights the ayah of the mushaf on the screen. Two players take turns, so the next ayah is ready before this one ends. Kept surahs are in the caches `sound` and `sound-done`, which updates of the app leave alone.
- **Places read lately, notes and backup:** also in `daily.js`, as `S.past`, `S.notes` and the file `ruwat-<date>.json`. Anything new that a reader makes must be added to `MADE`, `copyRead` and `copyMix`.
- **Khatmah:** `daily.js`. One for each riwayah, in `S.khatm`. Today's part is worked out once a day, from the pages and days left.
- **Search:** `search.js`, which `build.py` puts inside `app.js`. It looks through `shared/search.json`, made by `mushaf/search_index.py` from the published texts and, for the riwayat without one, from the mushaf pages (`mushaf/page_letters.py`), and draws every result from the mushaf pages.
- **Flowing ayah text:** `wordsOf` in `app.js` finds the words of a printed line by the jumps of the pen, and `rowsFrom` sets them one after another from the right. Search results and shared pictures use it.
- **Where ayat are:** the app finds the markers on the page itself. `shared/ayat.json`, made by `mushaf/ayat.py`, only says how many ayat end on each page and where a riwayah's ayah ends differ from Hafs.
- **Sharing** draws the ayah from the mushaf's own letters, line by line as printed. Text is never typed. The picture is made as soon as an ayah is chosen, so that sharing opens at once.
- **Checked:** on all 12,080 pages, each of the 12,647,057 letters and marks belongs to one ayah or to a basmala line, and no mark is separated from its letter.

## Keyboard

| Key | What it does |
|---|---|
| ← → | Next or previous page |
| Page Down, Page Up, Space, Shift+Space | Move down or up a tall page, then turn it |
| Home, End | First or last page |
| Enter | Choose the first ayah on the page |
| ↑ ↓ | Previous or next ayah, or word, when one is chosen, otherwise scroll a tall page |
| Tab, Enter | Move between buttons and press them |
| ↑ ↓ on the mushaf button | Change riwayah |
| Esc | Close whatever is open |

## Build

    python3 apps/web/build.py OUT

Everything it needs is in this repository:

| File in `shared/` | What it is |
|---|---|
| `mushaf.bin` | All the mushafs, made by [`mushaf/convert.py`](../../mushaf/FORMAT.md) from the Islamweb PDFs |
| `ours.bin` | Our own mushaf, in Hafs for now. See [the format](../../mushaf/FORMAT.md) |
| `surahs.json` | Surah names, number of ayat and first page, then the first page of each juz. From [quran-text](https://github.com/quran-ws/quran-text) |
| `names.ttf` | The King Fahd Complex font Uthmanic Hafs, unchanged |
| `titles.woff2` | Surah names in calligraphy, one drawing each, from [quran.com](https://github.com/quran/quran.com-frontend-next) |

`OUT` is the finished website. Open it through a local web server, such as `python3 -m http.server`, or put it online. The mushaf folder inside is named after its content, so files of two builds can never mix.

## How offline works

- `sw.js` carries a list of every file with its fingerprint. A file is saved only if its fingerprint matches, so a wifi login page or a broken download can never become a mushaf page.
- After opening, `app.js` downloads whatever is missing, nearest pages first, and continues after an interruption. On mobile data or with data saver on, it waits for the reader to tap Download in settings.
- Files live in Cache Storage. Settings, bookmarks and the last page are saved at every change, in localStorage and in IndexedDB. Browsers write localStorage to the phone seconds later, so only IndexedDB keeps the page when the app is stopped suddenly. The app asks the browser for persistent storage once everything is downloaded.
- The pages are stored exactly as compressed in `mushaf.bin`, 8 to a file, and unpacked when opened. The whole app takes about 10.5 MB. Our own mushaf, `ours.bin`, is downloaded only by readers who choose it, page by page or all at once. `pen.js` unpacks its pages in a worker.
- The app looks for a new version whenever it is opened or comes back to the front. It downloads only the files that changed, and once complete it takes over by itself and reopens on the same page.
- `_headers` is for Cloudflare Pages and [`vercel.json`](../../vercel.json) for Vercel. Both ask browsers to check for new versions and search engines not to list the site.
- Vercel builds and serves the site on every push, with no settings of its own. The Root Directory must be the base of this repository.
- The host must send the files unchanged. Turn off any option that rewrites HTML or JavaScript.

`ui.woff2` is a subset of [Readex Pro](https://github.com/google/fonts/tree/main/ofl/readexpro). `brackets.woff2` is only the two Quran brackets of [Markazi Text](https://github.com/google/fonts/tree/main/ofl/markazitext). Both are under the SIL Open Font License.
