# Instructions for agents

Read `README.md`, `docs/plan.md` and the README of the app you work on.

After each step, add to `docs/journey.md`: the problem, what was tried, what went wrong, what was chosen and why, with measured numbers. Add a before-and-after picture to `docs/pictures` when the change can be seen, under 150 KB. Posts are made from it. Public facts only.

- **Quran text:** never type, generate, correct or reformat it. Printed pages come only from `mushaf/convert.py`, and every page must pass `mushaf/verify.py`. Our own handwritten pages (`shared/ours.bin`) follow a printed mushaf word by word, and every ayah must have the words it has in the printed Hafs. Never fill a gap from memory, including qiraat differences. The only changes to the pages are the ones listed in `mushaf/ayah_numbers.json`, `mushaf/marks.json` and `mushaf/letters.json`, each approved by the owner.
- **This repository is public.** `shared/` holds the converted mushaf and the names font, so that the site builds from this repository alone. Never commit the PDFs, signing keys, tokens, or anyone's private information. Check `git status` before each commit.
- **New data, fonts, icons or audio:** check the licence first and keep its text. If there is none, ask. `shared/names.ttf` must stay exactly as published: its licence does not allow changing it, not even cutting it down.
- **Shared things go in `shared/`:** names and interface text are used by both apps. Don't copy them into one app.
- Every text needs Arabic and English. Text is never squeezed to fit a small window; it scrolls.
- Say plainly what was tested and what was not.
- **Alpha stage:** don't add code to support older versions or files already saved on phones. Downloading again is fine.
