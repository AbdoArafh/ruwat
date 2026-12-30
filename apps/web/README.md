# Web app (PWA)

The whole reader as a web app that installs to the home screen and works offline. It is also the design reference for the Android app: same screens, sizes, colours and motion.

## Decisions

- **Mushaf button.** Hold and slide: the names follow the finger, and letting go chooses. Tap: the same list stays open and scrolls; tap a name, the button or the page to choose. Same look and motion for both.
- **Page behind the list.** It changes instantly with every name, and the page itself never moves. A delay was tried and felt worse.
- **Known, left for later:** the mushafs were printed with different line spacing, so lines shift a little between riwayat. A shared line grid would fix most of it; a check of all 12,080 pages showed the lines separate cleanly.
- **Its icon** is half mushaf, half list, with the list starting from the right.
- **Icons.** [Phosphor](https://phosphoricons.com) regular (MIT licence), 22 px in the bars and 24 px in the 48 px mushaf button. Every touch area is 48 px. Our own icon is drawn on Phosphor's grid, and the list icon is mirrored in Arabic.
- **Colours.** Four papers (white, sepia, dark, black), black ink and one lapis blue accent. No green background.
- **Fonts.** King Fahd Complex Uthmanic Hafs for names of surahs and riwayat, Markazi Text for everything else.
- **Shapes.** Flat paper, thin lines, ayah markers as surah numbers. No floating cards, gradients or glass effects.
- **Motion.** Springs that a finger can catch at any moment. Panels and bars glide without bounce: about 0.55 s to open a panel, 0.35 s to close it. Turned off when the phone asks for reduced motion.
- **Every window size.** Text is never squeezed. If the whole page would be too small, it fills the width and scrolls. Wide windows show two facing pages. When the page needs the full height, the button hides while reading and comes back with the bars on a tap. Its corner still answers a hold or swipe while it is hidden.
- **Language.** English on English phones, Arabic on all others, until one is picked in settings; the choice is saved. All interface text follows it, including riwayah names. The English surah list also shows the Arabic names.
- **No comparison screen.**

## Ayat

- **Hold an ayah** to choose it. A bar shows its name, with bookmark and share. A tap anywhere closes it, and a hold on another ayah moves it. The bar opens at the top when the finger is low on the page, so it does not cover the ayah.
- **Switching riwayah keeps the ayah.** The place is stored as a position in Hafs numbering (`v`), so the right ayah is found even when its number, start or end differs.
- **Where ayat are:** the app finds the markers on the page itself. `shared/ayat.json`, made by `mushaf/ayat.py`, only says how many ayat end on each page and where a riwayah's ayah ends differ from Hafs.
- **Sharing** draws the ayah from the mushaf's own letters, line by line as printed. Text is never typed.
- **Checked:** on all 12,080 pages, each of the 12,647,062 letters and marks belongs to one ayah or to a basmala line, and no mark is separated from its letter. The exceptions are three stray dots printed below the text.

## Build

    pip install fonttools brotli
    python3 apps/web/build.py INPUTS OUT

`INPUTS` holds three files that are not in this repository:

| File | Where from |
|---|---|
| `mushaf.bin` | Made by [`mushaf/convert.py`](../../mushaf/FORMAT.md) from the Islamweb PDFs |
| `hafs.json` | Surah names and starts, from [quran-text](https://github.com/quran-ws/quran-text) |
| `names.ttf` | The King Fahd Complex font Uthmanic Hafs |

`OUT` is the finished website. Open it through a local web server, such as `python3 -m http.server`, or put it online. The mushaf folder inside is named after its content, so files of two builds can never mix.

## How offline works

- `sw.js` carries a list of every file with its fingerprint. A file is saved only if its fingerprint matches, so a wifi login page or a broken download can never become a mushaf page.
- After opening, `app.js` downloads whatever is missing, nearest pages first, and continues after an interruption. On mobile data or with data saver on, it waits for the reader to tap Download in settings.
- Files live in Cache Storage. Settings, bookmarks and the last page live in localStorage. The app asks the browser for persistent storage once everything is downloaded.
- A new version downloads only the files that changed, and takes over the next time the app is opened, once it is complete.
- `_headers` is for Cloudflare Pages and [`vercel.json`](../../vercel.json) for Vercel. Both ask browsers to check for new versions and search engines not to list the site.
- Vercel builds the site itself with [`vercel.sh`](vercel.sh). It fetches the three input files from a private repository, so it needs two environment variables, explained in that file. Without them the build stops with a message.
- The host must send the files unchanged. Turn off any option that rewrites HTML or JavaScript.

`ui.woff2` is a subset of [Markazi Text](https://github.com/google/fonts/tree/main/ofl/markazitext), under the SIL Open Font License.
