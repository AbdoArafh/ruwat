# Our own mushaf: the programs

An unfinished, private trial: the 604 pages of the 1405 AH Madinah mushaf, for all 20 riwayat, with the words that differ put together from the calligrapher's own strokes.

**Only programs are here.** The scans, the traced letters and the measured places are not in this repository, because the rights to that mushaf are not settled. Nothing here runs without them, and the app does not use any of it. The result is not an edition issued or approved by the King Fahd Complex.

Which words change, and how, comes only from this app's pages with their approved corrections. No Quran text is typed or made up here.

Run from a work folder that holds the data and a link named `repo` to this repository.

| Step | Programs |
|---|---|
| First tries, one page | `first_steps/` |
| Letters of the source, split into words and named | `seg2.py`, `lab.py`, `lab1.py`, `shp.py`, `gl.py` |
| Each word moved to its printed place | `put2.py`, then `refit.py`, `refit2.py`, `refit3.py`, `dedup.py` for words that landed wrong |
| Check: printed ink no word covers | `gapink.py` |
| The basmalas | `refb.py`, `v558.py` |
| Light records of every placed word | `meta.py` |
| What each riwayah changes | `model.py`, `diff.py`, `prune.py`, then `cmfix.py` once |
| Changed words put together | `comp2.py`, `stitch.py` |
| Pause signs, ayah ends | `pauses.py`, `ends.py` |
| Pages of all riwayat | `pages.py` |
| Words and signs that touch, on every line | `clash.py`, then `cl2.py` to see them |
| Repairs found by looking, used by `pages.py` | `fix.py`, after `ab2.py`, `meem.py` and `dash.py` |
| Checks: names of letters, missing signs, signs on signs, hooks of a tanwin, digits of ayah numbers | `ht.py`, `lost.py`, `w3.py`, `mk.py`, `touch.py`, `hooks.py`, `dig.py` |
| Checks against the app's own page, word by word: signs, lone alifs, order, size and names of letters, lost pieces | `check_*.py` |
| Can the places of words be predicted? | `predict.py` |
| Trial app and its tests | `mkapp.py`, `shot.js`, `owntest.js`, `tap.js`, `frame.js`, `phone.js`, `fill.py`, `many.py` |
