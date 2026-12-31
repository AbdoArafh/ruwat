# Open licence questions

What is settled is in the [README](../README.md). This page lists what is not, so that it stays apart from the rest.

| Content | Where it is | What is known | What is missing |
|---|---|---|---|
| Qiraat section of Al-Mawsuah al-Quraniyyah, Ibrahim al-Abyari (died 1994), published by Sijill al-Arab | Not in this repository, nor in the app's files. `apps/web/book.js` reads it live from the [Quranpedia API](https://api.quranpedia.net/api-docs) and shows the author, the volume, the page and a link. `shared/qiraat_book.json` holds page numbers only | The API is free for apps. The [data licence](https://api.quranpedia.net/dumps/LICENSE.md) allows use inside apps, and says that contemporary works remain the property of their authors and publishers. No reservation of rights was found in the scan, whose first volume lacks its title page | Permission from the heirs or the publisher. With it, the book can be made available offline |
| Ash-Shu'ara by Sheikh Abdul Fattah Al-Marsafi (died 1409 AH) | `shared/recitations/marsafi`, converted to a smaller size | Taken from [a public video](https://www.youtube.com/watch?v=1BDmqJCn0Ro) of 2020, at the owner's request. No licence is given there | Permission from the uploader or the Sheikh's family. To remove it: delete the folder and its row in `mushaf/our_recitations.json`, and run `mushaf/reciters.py` |
| Other recitations | Not in this repository, nor in the app's files. `shared/reciters.json` holds their names, addresses, sizes and counts of ayat | The [Quranpedia API](https://api.quranpedia.net/api-docs) gives these addresses and is free for apps. Its data may be published with credit and a link; the list was taken on 31 December 2026 | The terms of each reciter and publisher, and a plain word on keeping the files on the phone |

Quranpedia lists the books it removes for copyright reasons in its [manifest](https://api.quranpedia.net/dumps/manifest.json). If book 335 appears there, the book must be removed. It was not there on 31 December 2026.

To remove the book: take `LIVE` out of `apps/web/read.js`, and delete `apps/web/book.js`, `mushaf/qiraat_book.js` and `shared/qiraat_book.json` with the lines that load them.
