# Open licence questions

What is settled is in the [README](../README.md). This page lists what is not, so that it stays apart from the rest.

| Content | Where it is | What is known | What is missing |
|---|---|---|---|
| Qiraat section of Al-Mawsuah al-Quraniyyah, Ibrahim al-Abyari (died 1994), published by Sijill al-Arab | Not in this repository, nor in the app's files. `apps/web/book.js` reads it live from the [Quranpedia API](https://api.quranpedia.net/api-docs) and shows the author, the volume, the page and a link. `shared/qiraat_book.json` holds page numbers only | The API is free for apps. The [data licence](https://api.quranpedia.net/dumps/LICENSE.md) allows use inside apps, and says that contemporary works remain the property of their authors and publishers. No reservation of rights was found in the scan, whose first volume lacks its title page | Permission from the heirs or the publisher. With it, the book can be made available offline |

Quranpedia lists the books it removes for copyright reasons in its [manifest](https://api.quranpedia.net/dumps/manifest.json). If book 335 appears there, the tab must be removed. It was not there on 31 December 2026.

To remove the book: take `abyari` out of `WT` in `apps/web/words.js`, and delete `apps/web/book.js`, `mushaf/qiraat_book.js` and `shared/qiraat_book.json` with the lines that load them.
