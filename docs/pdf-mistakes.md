# Mistakes in the PDF mushafs

The twenty mushafs come from the PDFs of Islamweb. This is every mistake we have found in them: 919 places. Made by `mushaf/mistakes.py` from the lists the converter uses, so please don't edit it by hand.

| Kind | Places | In the app | List |
|---|---|---|---|
| Misprinted ayah numbers | 190 | corrected | `mushaf/ayah_numbers.json` |
| Marks, words and ayah ends found first | 23 | corrected | `mushaf/marks.json` |
| Marks and letters found in stages 7 and 7.5 | 706 | corrected | `mushaf/letters.json` |

## How to read the lists

- **Page and line** are those of the PDF. A line is counted from the top, without surah headings.
- **Ayah** is the number in that mushaf. Where Hafs has another number, it follows in brackets.
- **Word** is its place in the ayah of Hafs, with its plain spelling, only to help find it.
- **Tanween** is written in two ways: *stacked*, where the noon is pronounced clearly, and *staggered*, where it is merged or hidden.
- **Imala dot** is a filled dot under the letter, and the **taqlil circle** is an open one.
- **Source** is what the word was checked with: the published text of the King Fahd Complex, a page of a [printed mushaf](sources.md), or one of the [books of qiraat](sources.md). They were made apart from these PDFs.

## Mistakes by mushaf

| Mushaf | Ayah numbers | Found first | Stages 7 and 7.5 | All |
|---|---|---|---|---|
| [Qalun, قالون](#qalun-1) | 5 | 0 | 38 | 43 |
| [Warsh, ورش](#warsh-2) | 82 | 0 | 28 | 110 |
| [Al-Asbahani, الأصبهاني](#al-asbahani-21) | 6 | 3 | 43 | 52 |
| [Al-Bazzi, البزي](#al-bazzi-3) | 5 | 0 | 70 | 75 |
| [Qunbul, قنبل](#qunbul-4) | 6 | 1 | 108 | 115 |
| [Al-Duri (from Abu Amr), الدوري](#al-duri-from-abu-amr-5) | 5 | 1 | 53 | 59 |
| [Al-Susi, السوسي](#al-susi-6) | 6 | 1 | 56 | 63 |
| [Hisham, هشام](#hisham-7) | 1 | 0 | 11 | 12 |
| [Ibn Dhakwan, ابن ذكوان](#ibn-dhakwan-8) | 1 | 1 | 15 | 17 |
| [Shubah, شعبة](#shubah-9) | 0 | 2 | 14 | 16 |
| [Hafs, حفص](#hafs-10) | 0 | 1 | 10 | 11 |
| [Khalaf, خلف](#khalaf-11) | 0 | 2 | 17 | 19 |
| [Khallad, خلاد](#khallad-12) | 0 | 4 | 25 | 29 |
| [Abu al-Harith, أبو الحارث](#abu-al-harith-13) | 0 | 0 | 19 | 19 |
| [Al-Duri (from Al-Kisai), الدوري](#al-duri-from-al-kisai-14) | 0 | 1 | 13 | 14 |
| [Ibn Wardan, ابن وردان](#ibn-wardan-15) | 28 | 1 | 66 | 95 |
| [Ibn Jammaz, ابن جماز](#ibn-jammaz-16) | 28 | 1 | 66 | 95 |
| [Ruways, رويس](#ruways-17) | 9 | 2 | 17 | 28 |
| [Rawh, روح](#rawh-18) | 8 | 2 | 23 | 33 |
| [Ishaq and Idris, إسحاق وإدريس](#ishaq-and-idris-19) | 0 | 0 | 14 | 14 |

## Qalun 1

قالون عن نافع

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 112 | 5 المَائدة | 20 | 30 |
| 336 | 22 الحج | 20 | 30 |
| 337 | 22 الحج | 28 | 38 |
| 337 | 22 الحج | 29 | 39 |
| 399 | 29 العَنكبُوت | 33 | 28 |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 1 | 3 | 1:3 (Hafs 4) | 2 يوم | Missing kasra on م | King Fahd text |
| 1 | 6 | 1:7 | 6 المغضوب | Missing kasra on ب | King Fahd text |
| 6 | 10 | 2:33 (Hafs 34) | 13 الكافرين | Missing fatha on ن | King Fahd text |
| 46 | 4 | 2:270 (Hafs 271) | 13 ويكفر | Missing fatha on و | King Fahd text |
| 52 | 15 | 3:22 | 11 ناصرين | Missing kasra on ر | King Fahd text |
| 65 | 1 | 3:116 | 8 ولا | Missing fatha on و | King Fahd text |
| 90 | 9 | 4:76 (Hafs 77) | 33 لولا | Missing sukun on و | King Fahd text |
| 130 | 12 | 6:26 (Hafs 25) | 30 إلا | Missing kasra on ا | King Fahd text |
| 131 | 5 | 6:32 (Hafs 31) | 7 حتى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text |
| 138 | 15 | 6:91 (Hafs 90) | 8 لا | Missing shadda on لا | King Fahd text |
| 142 | 6 | 6:114 (Hafs 113) | 1 ولتصغى | Missing small alef on ي | King Fahd text |
| 171 | 2 | 7:160 | 8 موسى | Missing small alef on ي | King Fahd text |
| 174 | 11 | 7:186 | 7 ويذرهم | Missing fatha on و | King Fahd text |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 190 | 2 | 9:22 | 6 عنده | Extra madda on ه | King Fahd text |
| 267 | 8 | 16:1 | 1 أتى | Missing small alef on ي | King Fahd text |
| 273 | 9 | 16:61 | 13 إلى | Missing small alef on ي | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | Extra fatha printed inside the hamza | King Fahd text |
| 307 | 12 | 19:35 (Hafs 36) | 1 وإن | Missing fatha on و | King Fahd text |
| 312 | 14 | 20:11 (Hafs 12) | 9 طوى | Missing fatha on و | King Fahd text |
| 345 | 10 | 23:53 (Hafs 52) | 1 وإن | Missing fatha on و | King Fahd text |
| 349 | 11 | 23:117 (Hafs 116) | 5 لا | Extra madda on لا | King Fahd text |
| 359 | 8 | 24:62 (Hafs 64) | 1 ألا | Missing fatha on ا | King Fahd text |
| 359 | 12 | 25:1 | 5 على | Missing small alef on ي | King Fahd text |
| 383 | 5 | 27:69 (Hafs 67) | 4 أئذا | Extra kasra on ا | King Fahd text |
| 403 | 1 | 29:53 | 3 ولولا | Missing sukun on و | King Fahd text |
| 411 | 6 | 31:5 (Hafs 6) | 14 هزوا | Missing damma on ز | King Fahd text |
| 415 | 13 | 32:9 (Hafs 10) | 6 أئنا | Extra kasra on ا | King Fahd text |
| 419 | 14 | 33:14 | 9 لآتوها | Extra fatha on لا | King Fahd text |
| 424 | 1 | 33:45 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 444 | 15 | 36:69 (Hafs 70) | 1 لينذر | Missing kasra on ل and shadda on ل | King Fahd text |
| 493 | 2 | 43:48 (Hafs 49) | 2 ياأيها | Extra madda on ي | King Fahd text |
| 544 | 9 | 58:17 | 5 ولا | Missing fatha on و | King Fahd text |
| 556 | 14 | 64:9 | 16 ويدخله | Missing fatha on و | King Fahd text |
| 576 | 6 | 74:31 | 20 آمنوا | Extra madda on و | King Fahd text |
| 589 | 10 | 84:16 | 1 فلا | Extra fatha on لا, printed twice there | King Fahd text |
| 603 | 3 | 109:4 | 1 ولا | Missing fatha on و | King Fahd text |

## Warsh 2

ورش عن نافع

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 23 | 2 البَقَرَة | 151 | 150 |
| 137 | 6 الأنعَام | 76 | 77 |
| 137 | 6 الأنعَام | 77 | 78 |
| 137 | 6 الأنعَام | 78 | 79 |
| 137 | 6 الأنعَام | 79 | 80 |
| 137 | 6 الأنعَام | 80 | 81 |
| 137 | 6 الأنعَام | 81 | 82 |
| 138 | 6 الأنعَام | 82 | 83 |
| 138 | 6 الأنعَام | 83 | 84 |
| 138 | 6 الأنعَام | 84 | 85 |
| 138 | 6 الأنعَام | 85 | 86 |
| 138 | 6 الأنعَام | 86 | 87 |
| 138 | 6 الأنعَام | 87 | 88 |
| 138 | 6 الأنعَام | 88 | 89 |
| 138 | 6 الأنعَام | 89 | 90 |
| 138 | 6 الأنعَام | 90 | 91 |
| 140 | 6 الأنعَام | 95 | 96 |
| 140 | 6 الأنعَام | 96 | 97 |
| 140 | 6 الأنعَام | 97 | 98 |
| 140 | 6 الأنعَام | 98 | 99 |
| 140 | 6 الأنعَام | 99 | 100 |
| 140 | 6 الأنعَام | 100 | 101 |
| 140 | 6 الأنعَام | 101 | 102 |
| 141 | 6 الأنعَام | 102 | 103 |
| 141 | 6 الأنعَام | 103 | 104 |
| 141 | 6 الأنعَام | 104 | 105 |
| 141 | 6 الأنعَام | 105 | 106 |
| 141 | 6 الأنعَام | 106 | 107 |
| 141 | 6 الأنعَام | 107 | 108 |
| 141 | 6 الأنعَام | 108 | 109 |
| 141 | 6 الأنعَام | 109 | 110 |
| 141 | 6 الأنعَام | 110 | 111 |
| 142 | 6 الأنعَام | 111 | 112 |
| 142 | 6 الأنعَام | 112 | 113 |
| 142 | 6 الأنعَام | 113 | 114 |
| 142 | 6 الأنعَام | 114 | 115 |
| 142 | 6 الأنعَام | 115 | 116 |
| 142 | 6 الأنعَام | 116 | 117 |
| 142 | 6 الأنعَام | 117 | 118 |
| 142 | 6 الأنعَام | 118 | 119 |
| 143 | 6 الأنعَام | 119 | 120 |
| 143 | 6 الأنعَام | 120 | 121 |
| 143 | 6 الأنعَام | 121 | 122 |
| 143 | 6 الأنعَام | 122 | 123 |
| 143 | 6 الأنعَام | 123 | 124 |
| 143 | 6 الأنعَام | 124 | 125 |
| 144 | 6 الأنعَام | 125 | 126 |
| 144 | 6 الأنعَام | 126 | 127 |
| 144 | 6 الأنعَام | 127 | 128 |
| 144 | 6 الأنعَام | 128 | 129 |
| 144 | 6 الأنعَام | 129 | 130 |
| 144 | 6 الأنعَام | 130 | 131 |
| 146 | 6 الأنعَام | 138 | 139 |
| 146 | 6 الأنعَام | 139 | 140 |
| 146 | 6 الأنعَام | 140 | 141 |
| 146 | 6 الأنعَام | 141 | 142 |
| 146 | 6 الأنعَام | 142 | 143 |
| 147 | 6 الأنعَام | 143 | 144 |
| 147 | 6 الأنعَام | 144 | 145 |
| 147 | 6 الأنعَام | 145 | 146 |
| 147 | 6 الأنعَام | 146 | 147 |
| 148 | 6 الأنعَام | 147 | 148 |
| 148 | 6 الأنعَام | 148 | 149 |
| 148 | 6 الأنعَام | 149 | 150 |
| 148 | 6 الأنعَام | 150 | 151 |
| 148 | 6 الأنعَام | 151 | 152 |
| 149 | 6 الأنعَام | 152 | 153 |
| 149 | 6 الأنعَام | 153 | 154 |
| 149 | 6 الأنعَام | 154 | 155 |
| 149 | 6 الأنعَام | 155 | 156 |
| 149 | 6 الأنعَام | 156 | 157 |
| 149 | 6 الأنعَام | 157 | 158 |
| 150 | 6 الأنعَام | 158 | 159 |
| 150 | 6 الأنعَام | 159 | 160 |
| 150 | 6 الأنعَام | 160 | 161 |
| 150 | 6 الأنعَام | 161 | 162 |
| 150 | 6 الأنعَام | 162 | 163 |
| 150 | 6 الأنعَام | 163 | 164 |
| 150 | 6 الأنعَام | 164 | 165 |
| 150 | 6 الأنعَام | 165 | 166 |
| 150 | 6 الأنعَام | 166 | 167 |
| 345 | 23 المؤمنُون | 47 | 48 |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 21 | 1 | 2:134 (Hafs 135) | 9 ملة | Extra shadda on م | King Fahd text |
| 44 | 6 | 2:260 (Hafs 261) | 17 حبة | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | King Fahd text |
| 59 | 13 | 3:76 (Hafs 77) | 8 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 92 | 2 | 4:86 (Hafs 87) | 14 أصدق | Extra fatha on ا | King Fahd text |
| 93 | 4 | 4:91 (Hafs 92) | 33 مؤمنة | Extra damma on م, printed twice there | King Fahd text |
| 94 | 14 | 4:100 (Hafs 101) | 13 خفتم | Missing sukun on ف | King Fahd text |
| 180 | 10 | 8:31 | 3 عليهم | Extra damma on ه | King Fahd text |
| 188 | 12 | 9:12 | 11 أئمة | Missing fatha on ا | King Fahd text |
| 194 | 10 | 9:45 | 2 يستأذنك | Missing fatha on ت | King Fahd text |
| 224 | 8 | 11:24 | 9 مثلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 296 | 3 | 18:21 | 22 ربهم | Missing damma on ه | King Fahd text |
| 300 | 8 | 18:56 (Hafs 57) | 16 قلوبهم | Printed damma on ه; should be kasra on ه | King Fahd text |
| 308 | 3 | 19:41 | 8 نبيا | Printed tanween fath (staggered) on ي; should be tanween fath (stacked) on ي | King Fahd text |
| 323 | 1 | 21:11 | 4 قرية | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | King Fahd text |
| 333 | 11 | 22:13 | 9 ولبئس | Missing fatha on و | King Fahd text |
| 371 | 5 | 26:93 | 5 ينصرونكم | Missing fatha on ن | King Fahd text |
| 371 | 12 | 26:106 | 3 لهم | Missing damma on ه | King Fahd text |
| 381 | 10 | 27:53 (Hafs 51) | 5 مكرهم | Printed damma on ه; should be kasra on ه | King Fahd text |
| 496 | 11 | 44:14 (Hafs 15) | 4 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 501 | 5 | 45:24 (Hafs 25) | 12 ائتوا | Missing damma on ت | King Fahd text |
| 510 | 11 | 47:37 (Hafs 36) | 9 يؤتكم | Missing damma on ك | King Fahd text |
| 541 | 9 | 57:26 (Hafs 27) | 23 عليهم | Extra damma on ه | King Fahd text |
| 541 | 10 | 57:26 (Hafs 27) | 35 منهم | Extra damma on ه, printed twice there | King Fahd text |
| 551 | 14 | 61:5 | 21 يهدي | Missing kasra on د | King Fahd text |
| 585 | 4 | 80:9 | 1 وهو | Printed sukun on ه; should be damma on ه | King Fahd text |
| 600 | 12 | 102:6 | 1 لترون | Missing shadda on ن | King Fahd text |

## Al-Asbahani 21

الأصبهاني عن ورش

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 6 | 2 البَقَرَة | 37 | 36 |
| 8 | 2 البَقَرَة | 50 | 49 |
| 8 | 2 البَقَرَة | 57 | 56 |
| 23 | 2 البَقَرَة | 151 | 150 |
| 345 | 23 المؤمنُون | 47 | 48 |
| 502 | 45 الجاثِية | 36 | 35 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 3 | Missing mark | The small alef of إلى in 2:14 | The PDF leaves it out. This mushaf has it in the other 262 places of the word, and al-Azraq, the other way of Warsh, has it here too. Copied from 2:36 in the same mushaf, where it stands at the same place over the same letter |
| 314 | Missing mark | The small alef of إلى in 20:40 | The PDF leaves it out. This mushaf has it in the other 262 places of the word, and al-Azraq, the other way of Warsh, has it here too. Copied from 20:38 in the same mushaf, where it stands at the same place over the same letter |
| 390 | Missing mark | The small alef of إلى in 28:38 | The PDF leaves it out. This mushaf has it in the other 262 places of the word, and al-Azraq, the other way of Warsh, has it here too. Copied from 40:37 in the same mushaf, where it stands at the same place over the same letter |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 21 | 1 | 2:134 (Hafs 135) | 9 ملة | Extra shadda on م | printed mushaf, page 21 |
| 28 | 10 | 2:184 (Hafs 185) | 20 مريضا | Extra shadda on م | printed mushaf, page 28 |
| 33 | 12 | 2:212 (Hafs 214) | 26 ألا | Missing fatha on ا | printed mushaf, page 33 |
| 44 | 6 | 2:260 (Hafs 261) | 17 حبة | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 44 |
| 54 | 10 | 3:36 | 7 أنثى | Missing damma on ا | printed mushaf, page 54 |
| 59 | 13 | 3:76 (Hafs 77) | 8 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 59 |
| 94 | 14 | 4:100 (Hafs 101) | 13 خفتم | Missing sukun on ف | printed mushaf, page 94 |
| 133 | 2 | 6:47 (Hafs 46) | 2 أرأيتم | Missing fatha on ر | printed mushaf, page 133 |
| 142 | 8 | 6:115 (Hafs 114) | 10 مفصلا | Extra shadda on لا | printed mushaf, page 142 |
| 168 | 1 | 7:144 | 2 ياموسى | Missing small alef on ي | printed mushaf, page 168 |
| 180 | 10 | 8:31 | 3 عليهم | Extra damma on ه | printed mushaf, page 180 |
| 188 | 12 | 9:12 | 11 أئمة | Missing fatha on ا | printed mushaf, page 188 |
| 194 | 9 | 9:45 | 2 يستأذنك | Missing fatha on ت | printed mushaf, page 194 |
| 224 | 8 | 11:24 | 9 مثلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 224 |
| 247 | 5 | 12:99 | 5 آوى | Missing small alef on ي | the other 19 mushafs, and this mushaf in 20:71 |
| 252 | 1 | 13:21 (Hafs 19) | 11 أعمى | Missing small alef on ي | the other 19 mushafs, and this mushaf in 20:71 |
| 267 | 8 | 16:1 | 1 أتى | Missing small alef on ي | printed mushaf, page 267 |
| 282 | 3 | 17:1 | 11 الأقصى | Missing fatha on ص | printed mushaf, page 282 |
| 288 | 7 | 17:62 | 2 أرأيتك | Missing fatha on ر | printed mushaf, page 288 |
| 296 | 3 | 18:21 | 22 ربهم | Missing damma on ه | printed mushaf, page 296 |
| 301 | 2 | 18:62 (Hafs 63) | 2 أرأيت | Missing fatha on ر | printed mushaf, page 301 |
| 308 | 3 | 19:41 | 8 نبيا | Printed tanween fath (staggered) on ي; should be tanween fath (stacked) on ي | printed mushaf, page 308 |
| 314 | 1 | 20:37 (Hafs 38) | 6 يوحى | Missing small alef on ي | the other 19 mushafs, and this mushaf in 20:71 |
| 316 | 12 | 20:72 (Hafs 73) | 14 وأبقى | Missing small alef on ي | the other 19 mushafs, and this mushaf in 20:71 |
| 323 | 1 | 21:11 | 4 قرية | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 323 |
| 333 | 11 | 22:13 | 9 ولبئس | Missing fatha on و | printed mushaf, page 333 |
| 371 | 5 | 26:93 | 5 ينصرونكم | Missing fatha on ن | printed mushaf, page 371 |
| 371 | 12 | 26:106 | 3 لهم | Missing damma on ه | printed mushaf, page 371 |
| 400 | 13 | 29:37 | 6 دارهم | Missing kasra on ه | printed mushaf, page 400 |
| 462 | 4 | 39:33 (Hafs 34) | 7 جزاء | Missing damma on و | printed mushaf, page 462 |
| 471 | 2 | 40:34 | 14 حتى | Missing small alef on ي | the other 19 mushafs, and this mushaf in 20:71 |
| 496 | 11 | 44:14 (Hafs 15) | 4 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 496 |
| 510 | 10 | 47:37 (Hafs 36) | 9 يؤتكم | Missing damma on ك | printed mushaf, page 510 |
| 536 | 12 | 56:74 (Hafs 71) | 1 أفرأيتم | Missing damma on ت | printed mushaf, page 536 |
| 541 | 9 | 57:26 (Hafs 27) | 23 عليهم | Extra damma on ه | printed mushaf, page 541 |
| 574 | 6 | 73:8 (Hafs 9) | 4 لا | Missing fatha on لا | printed mushaf, page 574 |
| 595 | 14 | 92:7 | 2 لليسرى | Missing sukun on س | printed mushaf, page 595 |
| 596 | 1 | 92:10 | 2 للعسرى | Missing sukun on س | printed mushaf, page 595 |
| 597 | 13 | 96:9 | 1 أرأيت | Missing fatha on ر | printed mushaf, page 597 |
| 597 | 13 | 96:11 | 1 أرأيت | Missing fatha on ر | printed mushaf, page 597 |
| 598 | 1 | 96:13 | 1 أرأيت | Missing fatha on ر | printed mushaf, page 597 |
| 602 | 6 | 107:1 | 1 أرأيت | Missing fatha on ر | printed mushaf, page 602 |
| 602 | 11 | 108:1 | 2 أعطيناك | Missing sukun on ع | printed mushaf, page 602 |

## Al-Bazzi 3

البزي عن ابن كثير

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 112 | 5 المَائدة | 20 | 30 |
| 336 | 22 الحج | 20 | 30 |
| 337 | 22 الحج | 28 | 38 |
| 337 | 22 الحج | 29 | 39 |
| 339 | 22 الحج | 58 | 56 |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 3 | 15 | 2:15 (Hafs 16) | 11 مهتدين | Missing fatha on ن | King Fahd text |
| 14 | 3 | 2:88 (Hafs 89) | 19 ما | Missing fatha on م | King Fahd text |
| 16 | 14 | 2:104 (Hafs 105) | 13 من | Extra shadda on م | King Fahd text |
| 19 | 15 | 2:125 (Hafs 126) | 23 قليلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 20 | 15 | 2:133 (Hafs 134) | 8 ولكم | Printed fatha on ك; should be damma on ك | King Fahd text |
| 31 | 5 | 2:196 (Hafs 198) | 11 من | Extra shadda on م | King Fahd text |
| 46 | 4 | 2:270 (Hafs 271) | 13 ويكفر | Missing fatha on و | King Fahd text |
| 65 | 1 | 3:116 | 8 ولا | Missing fatha on و | King Fahd text |
| 67 | 1 | 3:133 | 1 وسارعوا | Extra madda on و | King Fahd text |
| 77 | 3 | 4:1 | 15 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 77 | 11 | 4:5 | 15 قولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 90 | 9 | 4:76 (Hafs 77) | 33 لولا | Missing sukun on و | King Fahd text |
| 98 | 14 | 4:126 (Hafs 127) | 26 من | Missing fatha on ن | King Fahd text |
| 106 | 4 | 4:175 (Hafs 176) | 36 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 142 | 6 | 6:114 (Hafs 113) | 1 ولتصغى | Missing small alef on ي | King Fahd text |
| 157 | 14 | 7:56 (Hafs 57) | 13 ثقالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 171 | 2 | 7:160 | 8 موسى | Missing small alef on ي | King Fahd text |
| 171 | 10 | 7:162 | 5 قولا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 173 | 13 | 7:177 | 2 مثلا | Missing fatha on ث | King Fahd text |
| 174 | 12 | 7:186 | 7 ويذرهم | Missing fatha on و | King Fahd text |
| 175 | 5 | 7:189 | 15 حملا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 190 | 2 | 9:22 | 6 عنده | Extra madda on ه | King Fahd text |
| 199 | 1 | 9:74 (Hafs 73) | 1 ياأيها | Extra madda on ي | King Fahd text |
| 221 | 14 | 11:5 | 13 يسرون | Missing fatha on ن | King Fahd text |
| 224 | 8 | 11:24 | 9 مثلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 245 | 3 | 12:80 | 7 كبيرهم | Missing damma on ه | King Fahd text |
| 258 | 14 | 14:26 (Hafs 24) | 6 مثلا | Missing fatha on ث | King Fahd text |
| 265 | 1 | 15:52 | 3 عليه | Printed damma on ه and small waw on ه; should be kasra on ه and small ya on ه | King Fahd text |
| 267 | 8 | 16:1 | 1 أتى | Missing small alef on ي | King Fahd text |
| 273 | 9 | 16:61 | 13 إلى | Missing small alef on ي | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 291 | 14 | 17:95 | 10 عليهم | Printed damma on ه; should be kasra on ه | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | Extra fatha printed inside the hamza | King Fahd text |
| 298 | 10 | 18:41 (Hafs 42) | 5 كفيه | Printed damma on ه and small waw on ه; should be kasra on ه and small ya on ه | King Fahd text |
| 304 | 6 | 18:98 (Hafs 102) | 14 نزلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 307 | 12 | 19:35 (Hafs 36) | 1 وإن | Missing fatha on و | King Fahd text |
| 320 | 9 | 20:118 (Hafs 121) | 3 فبدت | A gap splits the word before its last letter | King Fahd text |
| 322 | 10 | 21:7 | 5 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 345 | 10 | 23:53 (Hafs 52) | 1 وإن | Missing fatha on و | King Fahd text |
| 349 | 11 | 23:117 (Hafs 116) | 5 لا | Extra madda on لا | King Fahd text |
| 359 | 8 | 24:62 (Hafs 64) | 1 ألا | Missing fatha on ا | King Fahd text |
| 361 | 6 | 25:16 | 10 مسئولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 363 | 12 | 25:41 | 11 رسولا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 367 | 4 | 26:4 (Hafs 5) | 3 من | Extra shadda on م | King Fahd text |
| 378 | 5 | 27:16 | 16 لهو | Printed sukun on ه; should be damma on ه | King Fahd text |
| 407 | 7 | 30:27 (Hafs 28) | 18 فيه | Printed damma on ه and small waw on ه; should be kasra on ه and small ya on ه | King Fahd text |
| 410 | 15 | 30:59 (Hafs 60) | 10 يوقنون | Missing fatha on ن | King Fahd text |
| 419 | 13 | 33:14 | 9 لآتوها | Extra fatha on لا | King Fahd text |
| 423 | 4 | 33:37 | 19 مبديه | Printed damma on ه and small waw on ه; should be kasra on ه and small ya on ه | King Fahd text |
| 424 | 2 | 33:45 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 426 | 5 | 33:56 | 11 عليه | Missing small ya on ه | King Fahd text |
| 444 | 15 | 36:69 (Hafs 70) | 1 لينذر | Missing shadda on ل | King Fahd text |
| 451 | 2 | 37:130 | 2 على | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text |
| 459 | 10 | 39:9 (Hafs 8) | 30 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 475 | 3 | 40:67 | 22 من | Missing fatha on م | King Fahd text |
| 493 | 2 | 43:48 (Hafs 49) | 2 ياأيها | Extra madda on ي | King Fahd text |
| 502 | 5 | 45:35 (Hafs 36) | 7 رب | Missing shadda on ب | King Fahd text |
| 508 | 5 | 47:16 (Hafs 15) | 1 مثل | Extra shadda on م | King Fahd text |
| 510 | 12 | 47:39 (Hafs 38) | 1 هاأنتم | Extra madda on ه | King Fahd text |
| 515 | 14 | 49:4 | 9 يعقلون | Missing fatha on ن | King Fahd text |
| 529 | 9 | 54:19 | 2 أرسلنا | Missing sukun on ل | King Fahd text |
| 544 | 9 | 58:17 | 5 ولا | Missing fatha on و | King Fahd text |
| 551 | 1 | 60:12 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 558 | 2 | 65:1 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 560 | 2 | 66:1 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 561 | 6 | 66:9 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 589 | 10 | 84:16 | 1 فلا | Extra fatha on لا, printed twice there | King Fahd text |
| 595 | 9 | 91:16 (Hafs 15) | 1 ولا | Missing fatha on و | King Fahd text |
| 603 | 3 | 109:4 | 1 ولا | Missing fatha on و | King Fahd text |

## Qunbul 4

قنبل عن ابن كثير

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 66 | 3 آل عِمران | 127 | 126 |
| 112 | 5 المَائدة | 20 | 30 |
| 336 | 22 الحج | 20 | 30 |
| 337 | 22 الحج | 28 | 38 |
| 337 | 22 الحج | 29 | 39 |
| 339 | 22 الحج | 58 | 56 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 75 | Ayah number in the wrong place | Ayah number 193 in surah 3 goes back before ربنا | The number stands after the first word of the next ayah. The other mushafs and the ayah count have it before that word. The line takes the places it has in al-Bazzi, where it has the same letters in the same size |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 16 | 14 | 2:104 (Hafs 105) | 13 من | Extra shadda on م | King Fahd text |
| 19 | 15 | 2:125 (Hafs 126) | 23 قليلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 31 | 6 | 2:196 (Hafs 198) | 11 من | Extra shadda on م | King Fahd text |
| 35 | 13 | 2:221 (Hafs 223) | 14 ملاقوه | Printed fatha on م; should be damma on م | King Fahd text |
| 38 | 6 | 2:233 (Hafs 235) | 25 قولا | Missing sukun on و | King Fahd text |
| 46 | 4 | 2:270 (Hafs 271) | 13 ويكفر | Missing fatha on و | King Fahd text |
| 51 | 12 | 3:14 | 23 حسن | Printed fatha on ن; should be damma on ن | King Fahd text |
| 63 | 4 | 3:102 | 12 مسلمون | Missing damma on م | King Fahd text |
| 65 | 1 | 3:116 | 8 ولا | Missing fatha on و | King Fahd text |
| 67 | 1 | 3:133 | 1 وسارعوا | Extra madda on و | King Fahd text |
| 68 | 2 | 3:142 | 2 حسبتم | Missing sukun on ب | King Fahd text |
| 70 | 10 | 3:155 | 17 عنهم | Missing damma on ه | King Fahd text |
| 71 | 14 | 3:165 | 7 قلتم | Missing sukun on ل | King Fahd text |
| 77 | 3 | 4:1 | 15 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 77 | 6 | 4:3 | 2 خفتم | Missing sukun on ف | King Fahd text |
| 77 | 11 | 4:5 | 15 قولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 81 | 15 | 4:23 | 48 قد | Missing sukun on د | King Fahd text |
| 83 | 3 | 4:28 | 5 عنكم | Missing damma on ك | King Fahd text |
| 90 | 9 | 4:76 (Hafs 77) | 33 لولا | Missing sukun on و | King Fahd text |
| 100 | 6 | 4:135 (Hafs 136) | 14 أنزل | Printed fatha on ز; should be kasra on ز | King Fahd text |
| 106 | 4 | 4:175 (Hafs 176) | 36 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 114 | 15 | 5:43 (Hafs 41) | 59 لهم | Missing damma on ه | King Fahd text |
| 130 | 10 | 6:25 (Hafs 24) | 8 ما | Missing fatha on م | King Fahd text |
| 130 | 13 | 6:26 (Hafs 25) | 30 إلا | Missing kasra on ا | King Fahd text |
| 131 | 5 | 6:32 (Hafs 31) | 7 حتى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 138 | 15 | 6:91 (Hafs 90) | 8 لا | Missing shadda on لا | King Fahd text |
| 142 | 6 | 6:114 (Hafs 113) | 1 ولتصغى | Missing small alef on ي | King Fahd text |
| 157 | 13 | 7:56 (Hafs 57) | 13 ثقالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 171 | 2 | 7:160 | 8 موسى | Missing small alef on ي | King Fahd text |
| 171 | 9 | 7:161 | 17 لكم | Printed sukun on م; should be damma on م and small waw on م | King Fahd text |
| 171 | 10 | 7:162 | 5 قولا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا and sukun on و | King Fahd text |
| 173 | 13 | 7:177 | 2 مثلا | Missing fatha on ث | King Fahd text |
| 174 | 12 | 7:186 | 7 ويذرهم | Missing fatha on و | King Fahd text |
| 175 | 5 | 7:189 | 15 حملا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 176 | 11 | 7:204 | 2 قرئ | Missing fatha on ي | King Fahd text |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 190 | 2 | 9:22 | 6 عنده | Extra madda on ه | King Fahd text |
| 198 | 3 | 9:69 | 21 وخضتم | Missing sukun on ض | King Fahd text |
| 199 | 1 | 9:74 (Hafs 73) | 1 ياأيها | Extra madda on ي | King Fahd text |
| 204 | 15 | 9:112 (Hafs 111) | 32 بايعتم | Missing sukun on ع | King Fahd text |
| 224 | 8 | 11:24 | 9 مثلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 245 | 3 | 12:80 | 7 كبيرهم | Missing damma on ه | King Fahd text |
| 248 | 1 | 12:104 | 3 عليه | Printed damma on ه and small waw on ه; should be kasra on ه and small ya on ه | King Fahd text |
| 258 | 14 | 14:26 (Hafs 24) | 6 مثلا | Missing fatha on ث | King Fahd text |
| 263 | 5 | 15:20 | 6 لستم | Missing sukun on س | King Fahd text |
| 265 | 1 | 15:52 | 3 عليه | Printed damma on ه and small waw on ه; should be kasra on ه and small ya on ه | King Fahd text |
| 267 | 8 | 16:1 | 1 أتى | Missing small alef on ي | King Fahd text |
| 268 | 15 | 16:14 | 16 فيه | Printed damma on ه and small waw on ه; should be kasra on ه and small ya on ه | King Fahd text |
| 273 | 9 | 16:61 | 13 إلى | Missing small alef on ي | King Fahd text |
| 289 | 2 | 17:67 | 15 أعرضتم | Missing sukun on ض | King Fahd text |
| 289 | 9 | 17:71 | 5 بإمامهم | Missing kasra on م | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 292 | 4 | 17:98 | 3 بأنهم | Extra kasra on ه | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | Extra fatha printed inside the hamza | King Fahd text |
| 295 | 3 | 18:16 | 19 مرفقا | Extra kasra on ف | King Fahd text |
| 302 | 5 | 18:76 (Hafs 77) | 23 عليه | Extra shadda on ع | King Fahd text |
| 304 | 6 | 18:98 (Hafs 102) | 14 نزلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 307 | 12 | 19:35 (Hafs 36) | 1 وإن | Missing fatha on و | King Fahd text |
| 322 | 10 | 21:7 | 5 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 338 | 4 | 22:47 (Hafs 49) | 6 لكم | Printed sukun on م; should be damma on م and small waw on م | King Fahd text |
| 338 | 14 | 22:53 (Hafs 55) | 7 منه | Missing small waw on ه | King Fahd text |
| 345 | 10 | 23:53 (Hafs 52) | 1 وإن | Missing fatha on و | King Fahd text |
| 348 | 9 | 23:100 (Hafs 99) | 3 جاء | Missing fatha on ء | King Fahd text |
| 349 | 11 | 23:117 (Hafs 116) | 5 لا | Extra madda on لا | King Fahd text |
| 352 | 1 | 24:21 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 359 | 8 | 24:62 (Hafs 64) | 1 ألا | Missing fatha on ا | King Fahd text |
| 361 | 6 | 25:16 | 10 مسئولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | King Fahd text |
| 363 | 12 | 25:41 | 11 رسولا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 367 | 4 | 26:4 (Hafs 5) | 3 من | Extra shadda on م | King Fahd text |
| 374 | 9 | 26:173 | 3 مطرا | Missing fatha on م | King Fahd text |
| 378 | 5 | 27:16 | 16 لهو | Printed sukun on ه; should be damma on ه | King Fahd text |
| 380 | 14 | 27:45 (Hafs 44) | 11 ساقيها | Missing fatha on س | King Fahd text |
| 403 | 1 | 29:53 | 3 ولولا | Missing sukun on و | King Fahd text |
| 411 | 6 | 31:5 (Hafs 6) | 14 هزوا | Missing damma on ز | King Fahd text |
| 413 | 2 | 31:19 (Hafs 20) | 15 نعمه | Printed fatha on ع; should be sukun on ع | King Fahd text |
| 419 | 13 | 33:14 | 9 لآتوها | Extra fatha on لا | King Fahd text |
| 424 | 2 | 33:45 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 425 | 5 | 33:52 | 7 ولا | Extra madda on لا | King Fahd text |
| 426 | 1 | 33:55 | 10 ولا | Extra madda on لا | King Fahd text |
| 426 | 5 | 33:56 | 11 عليه | Missing small ya on ه | King Fahd text |
| 444 | 15 | 36:69 (Hafs 70) | 1 لينذر | Missing shadda on ل | King Fahd text |
| 451 | 2 | 37:130 | 2 على | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 453 | 14 | 38:14 (Hafs 15) | 3 هؤلاء | Extra madda on ه | King Fahd text |
| 459 | 10 | 39:9 (Hafs 8) | 30 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | King Fahd text |
| 462 | 10 | 39:36 (Hafs 38) | 11 ما | Extra shadda on م | King Fahd text |
| 466 | 11 | 39:70 (Hafs 73) | 4 ربهم | Printed sukun on م; should be damma on م and small waw on م | King Fahd text |
| 472 | 8 | 40:45 | 6 وحاق | Missing fatha on ق | King Fahd text |
| 475 | 3 | 40:67 | 22 من | Missing fatha on م | King Fahd text |
| 493 | 2 | 43:48 (Hafs 49) | 2 ياأيها | Extra madda on ي | King Fahd text |
| 501 | 15 | 45:31 (Hafs 32) | 12 ما | Missing fatha on م | King Fahd text |
| 508 | 5 | 47:16 (Hafs 15) | 1 مثل | Extra shadda on م | King Fahd text |
| 517 | 5 | 49:13 | 11 لتعارفوا | Extra madda on و | King Fahd text |
| 529 | 9 | 54:19 | 2 أرسلنا | Missing sukun on ل | King Fahd text |
| 544 | 9 | 58:17 | 5 ولا | Missing fatha on و | King Fahd text |
| 551 | 1 | 60:12 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 555 | 14 | 63:11 | 6 جاء | Missing fatha on ج | King Fahd text |
| 558 | 2 | 65:1 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 560 | 2 | 66:1 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 561 | 6 | 66:9 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 573 | 8 | 72:23 (Hafs 22) | 8 ولن | Missing sukun on ن | King Fahd text |
| 576 | 6 | 74:31 | 20 آمنوا | Extra madda on و | King Fahd text |
| 581 | 2 | 77:23 | 1 فقدرنا | Printed sukun on د; should be fatha on د | King Fahd text |
| 583 | 6 | 78:41 (Hafs 40) | 5 يوم | Missing fatha on م | King Fahd text |
| 589 | 10 | 84:16 | 1 فلا | Extra fatha on لا, printed twice there | King Fahd text |
| 595 | 1 | 90:20 | 1 عليهم | Extra damma on ه | King Fahd text |
| 595 | 9 | 91:16 (Hafs 15) | 1 ولا | Missing fatha on و | King Fahd text |
| 598 | 6 | 97:5 (Hafs 4) | 1 تنزل | Extra shadda on ت | King Fahd text |
| 603 | 3 | 109:4 | 1 ولا | Missing fatha on و | King Fahd text |

## Al-Duri (from Abu Amr) 5

الدوري عن أبي عمرو

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 309 | 19 مَريَم | 590 | 59 |
| 404 | 30 الرُّوم | 3 | 4 |
| 452 | 37 الصَّافَات | 1690 | 169 |
| 481 | 41 فُصِّلَت | 37 | 38 |
| 481 | 41 فُصِّلَت | 38 | 39 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 308 | Extra mark | A small dot, below the last line | It belongs to no letter. The PDFs use this shape only five times, and the other mushafs have nothing in the same place |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 46 | 4 | 2:272 (Hafs 271) | 13 ويكفر | Missing fatha on و | King Fahd text |
| 56 | 5 | 3:49 | 7 جئتكم | Printed fatha on ج; should be kasra on ج | King Fahd text |
| 56 | 8 | 3:49 | 28 الموتى | Missing small alef on ي | King Fahd text |
| 65 | 1 | 3:116 | 8 ولا | Missing fatha on و | King Fahd text |
| 90 | 9 | 4:76 (Hafs 77) | 33 لولا | Missing sukun on و | King Fahd text |
| 95 | 8 | 4:101 (Hafs 102) | 60 للكافرين | Printed taqlil circle on ك; should be imala dot on ك | King Fahd text |
| 96 | 6 | 4:108 (Hafs 109) | 7 الدنيا | Printed fatha on ي; should be taqlil circle on ي | King Fahd text |
| 130 | 12 | 6:25 | 21 حتى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 130 | 13 | 6:25 | 30 إلا | Missing kasra on ا | King Fahd text |
| 131 | 5 | 6:31 | 7 حتى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 138 | 15 | 6:90 | 8 لا | Missing shadda on لا | King Fahd text |
| 138 | 15 | 6:90 | 15 ذكرى | Printed taqlil circle on ر; should be imala dot on ر | King Fahd text |
| 139 | 12 | 6:94 | 2 جئتمونا | Printed fatha on ج; should be kasra on ج | King Fahd text |
| 142 | 6 | 6:113 | 1 ولتصغى | Missing small alef on ي. The King Fahd text also has a madda, left out because this mushaf is بالقصر | King Fahd text |
| 145 | 8 | 6:135 | 14 الدار | Missing shadda on د | King Fahd text |
| 146 | 2 | 6:138 | 14 ظهورها | Printed fatha on ظ; should be damma on ظ | King Fahd text |
| 174 | 11 | 7:185 (Hafs 186) | 7 ويذرهم | Missing fatha on و | King Fahd text |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 181 | 12 | 8:39 (Hafs 38) | 15 سنة | Printed fatha on س; should be damma on س | King Fahd text |
| 203 | 1 | 9:101 (Hafs 100) | 5 والأنصار | Printed taqlil circle on ص; should be imala dot on ص | King Fahd text |
| 218 | 3 | 10:81 | 7 به | Missing small ya on ه | King Fahd text |
| 221 | 10 | 11:3 | 10 إلى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 236 | 12 | 12:12 | 4 يرتع | Missing shadda on ن | King Fahd text |
| 261 | 11 | 14:47 (Hafs 48) | 10 القهار | Missing imala dot on ه | King Fahd text |
| 263 | 11 | 15:27 | 6 نار | Missing imala dot on ا | King Fahd text |
| 267 | 8 | 16:1 | 1 أتى | Missing small alef on ي. The King Fahd text also has a madda, left out because this mushaf is بالقصر | King Fahd text |
| 273 | 9 | 16:61 | 13 إلى | Missing small alef on ي. The King Fahd text also has a madda, left out because this mushaf is بالقصر | King Fahd text |
| 280 | 15 | 16:118 | 9 قبل | Missing damma on ل | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 307 | 12 | 19:35 (Hafs 36) | 1 وإن | Missing fatha on و | King Fahd text |
| 345 | 10 | 23:53 (Hafs 52) | 1 وإن | Missing fatha on و | King Fahd text |
| 349 | 8 | 23:113 (Hafs 112) | 3 لبثتم | Extra sukun on ث | King Fahd text |
| 349 | 9 | 23:115 (Hafs 114) | 3 لبثتم | Extra sukun on ث | King Fahd text |
| 349 | 11 | 23:117 (Hafs 116) | 5 لا | Extra madda on لا | King Fahd text |
| 359 | 8 | 24:64 | 1 ألا | Missing fatha on ا | King Fahd text |
| 403 | 1 | 29:52 (Hafs 53) | 3 ولولا | Missing sukun on و | King Fahd text |
| 411 | 6 | 31:5 (Hafs 6) | 14 هزوا | Missing damma on ز | King Fahd text |
| 416 | 1 | 32:11 (Hafs 12) | 2 ترى | Missing small alef on ي. The King Fahd text also has a madda, left out because this mushaf is بالقصر | King Fahd text |
| 421 | 10 | 33:28 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 434 | 6 | 34:54 | 1 وحيل | Missing fatha on ل | King Fahd text |
| 443 | 1 | 36:40 (Hafs 41) | 5 ذريتهم | Missing shadda on ي | King Fahd text |
| 444 | 15 | 36:69 (Hafs 70) | 1 لينذر | Missing kasra on ل and shadda on ل | King Fahd text |
| 511 | 14 | 48:9 | 4 وتعزروه | Missing fatha on و | King Fahd text |
| 515 | 10 | 49:2 | 9 النبي | An extra alef before the word | King Fahd text |
| 529 | 5 | 54:12 | 6 على | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 544 | 9 | 58:17 | 5 ولا | Missing fatha on و | King Fahd text |
| 549 | 5 | 60:1 | 36 وأنا | Missing small circle on ا | King Fahd text |
| 556 | 14 | 64:9 | 16 ويدخله | Missing fatha on و | King Fahd text |
| 589 | 11 | 84:14 (Hafs 16) | 1 فلا | Extra fatha on لا, printed twice there | King Fahd text |
| 596 | 10 | 93:10 | 1 وأما | Extra fatha on ا | King Fahd text |
| 596 | 11 | 93:10 | 2 السائل | Missing fatha on ل | King Fahd text |
| 603 | 3 | 109:4 | 1 ولا | Missing fatha on و | King Fahd text |

## Al-Susi 6

السوسي عن أبي عمرو

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 1 | 1 الفَاتِحة | 2 | 1 |
| 309 | 19 مَريَم | 590 | 59 |
| 404 | 30 الرُّوم | 3 | 4 |
| 452 | 37 الصَّافَات | 1690 | 169 |
| 481 | 41 فُصِّلَت | 37 | 38 |
| 481 | 41 فُصِّلَت | 38 | 39 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 182 | Ayah ends in the wrong place | In surah 8, ayah 43 now begins after the first كان مفعولا, not the second, and the markers up to 45 follow | Al-Duri, the other narrator from Abu Amr, has the marker after the first, and so does the published ayah count. The words take the places they have on the same page of al-Duri; their shapes and colours stay those of al-Susi |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 3 | 1 | 2:5 (Hafs 6) | 6 أأنذرتهم | Extra small alef on ا | King Fahd text |
| 46 | 4 | 2:272 (Hafs 271) | 13 ويكفر | Missing fatha on و | King Fahd text |
| 56 | 8 | 3:49 | 28 الموتى | Missing small alef on ي | King Fahd text |
| 65 | 1 | 3:116 | 8 ولا | Missing fatha on و | King Fahd text |
| 90 | 9 | 4:76 (Hafs 77) | 33 لولا | Missing sukun on و | King Fahd text |
| 95 | 13 | 4:103 (Hafs 104) | 13 وترجون | Missing fatha on ن | King Fahd text |
| 103 | 1 | 4:154 (Hafs 155) | 8 الأنبياء | Missing fatha on لا and sukun on لا | King Fahd text |
| 125 | 2 | 5:107 (Hafs 104) | 16 آباءنا | Extra madda on ا | King Fahd text |
| 130 | 13 | 6:25 | 30 إلا | Missing kasra on ا | King Fahd text |
| 134 | 2 | 6:53 | 11 بيننا | Extra madda on ا | King Fahd text |
| 138 | 15 | 6:90 | 8 لا | Missing shadda on لا | King Fahd text |
| 142 | 6 | 6:113 | 1 ولتصغى | Missing small alef on ي | King Fahd text |
| 145 | 8 | 6:135 | 14 الدار | Missing shadda on د | King Fahd text |
| 146 | 2 | 6:138 | 14 ظهورها | Printed fatha on ظ; should be damma on ظ | King Fahd text |
| 174 | 12 | 7:185 (Hafs 186) | 7 ويذرهم | Missing fatha on و | King Fahd text |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 190 | 2 | 9:23 (Hafs 22) | 6 عنده | Extra madda on ه | King Fahd text |
| 218 | 3 | 10:81 | 7 به | Missing small ya on ه | King Fahd text |
| 221 | 10 | 11:3 | 10 إلى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text |
| 225 | 14 | 11:37 | 1 واصنع | Missing kasra on ع | King Fahd text |
| 245 | 11 | 12:84 | 4 ياأسفى | Missing fatha on ف | King Fahd text |
| 273 | 9 | 16:61 | 13 إلى | Missing small alef on ي | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 307 | 12 | 19:35 (Hafs 36) | 1 وإن | Missing fatha on و | King Fahd text |
| 345 | 10 | 23:53 (Hafs 52) | 1 وإن | Missing fatha on و | King Fahd text |
| 349 | 12 | 23:117 (Hafs 116) | 5 لا | Missing fatha on لا | King Fahd text |
| 359 | 8 | 24:64 | 1 ألا | Missing fatha on ا | King Fahd text |
| 359 | 10 | 24:64 | 14 يرجعون | Missing fatha on ن | King Fahd text |
| 384 | 13 | 27:88 (Hafs 87) | 17 أتوه | Extra sukun on و | King Fahd text |
| 390 | 4 | 28:37 | 14 الدار | Missing shadda on د | King Fahd text |
| 403 | 1 | 29:52 (Hafs 53) | 3 ولولا | Missing sukun on و | King Fahd text |
| 416 | 1 | 32:11 (Hafs 12) | 2 ترى | Missing small alef on ي | King Fahd text |
| 421 | 10 | 33:28 | 1 ياأيها | Extra madda on ي | King Fahd text |
| 443 | 1 | 36:40 (Hafs 41) | 5 ذريتهم | Missing shadda on ي | King Fahd text |
| 444 | 15 | 36:69 (Hafs 70) | 1 لينذر | Missing kasra on ل and shadda on ل | King Fahd text |
| 493 | 2 | 43:48 (Hafs 49) | 2 ياأيها | Extra madda on ي | King Fahd text |
| 511 | 14 | 48:9 | 4 وتعزروه | Missing fatha on و | King Fahd text |
| 518 | 6 | 50:6 | 2 ينظروا | Extra madda on و | King Fahd text |
| 529 | 5 | 54:12 | 6 على | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text |
| 537 | 9 | 56:96 (Hafs 95) | 2 هذا | Extra fatha on ا | King Fahd text |
| 537 | 10 | 56:96 (Hafs 95) | 3 لهو | Missing fatha on و | King Fahd text |
| 544 | 9 | 58:17 | 5 ولا | Missing fatha on و | King Fahd text |
| 549 | 5 | 60:1 | 36 وأنا | Missing small circle on ا | King Fahd text |
| 556 | 14 | 64:9 | 16 ويدخله | Missing fatha on و | King Fahd text |
| 576 | 6 | 74:31 | 20 آمنوا | Extra madda on و | King Fahd text |
| 578 | 1 | 75:19 (Hafs 20) | 3 تحبون | Missing kasra on ح | King Fahd text |
| 589 | 11 | 84:14 (Hafs 16) | 1 فلا | Extra fatha on لا, printed twice there | King Fahd text |
| 591 | 10 | 87:1 | 4 الأعلى | Missing fatha on ل | King Fahd text |
| 592 | 1 | 87:11 | 2 الأشقى | Missing fatha on ق, and the end of the word is red though there is no taqlil when joining | King Fahd text |
| 594 | 2 | 89:23 | 9 الذكرى | Extra damma on ي | King Fahd text |
| 594 | 2 | 89:24 | 1 يقول | Missing damma on ل | King Fahd text |
| 596 | 3 | 92:15 | 4 الأشقى | Missing fatha on ق, and the end of the word is red though there is no taqlil when joining | King Fahd text |
| 596 | 4 | 92:17 | 2 الأتقى | Missing fatha on ق, and the end of the word is red though there is no taqlil when joining | King Fahd text |
| 598 | 1 | 96:14 | 2 يعلم | Missing fatha on ل | King Fahd text |
| 603 | 3 | 109:4 | 1 ولا | Missing fatha on و | King Fahd text |

## Hisham 7

هشام عن ابن عامر

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 172 | 7 الأعرَاف | 162 | 163 |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 27 | 1 | 2:176 (Hafs 177) | 8 والمغرب | Missing و before المغرب | King Fahd text of another riwayah; all ten readers have it |
| 56 | 4 | 3:47 (Hafs 48) | 1 ويعلمه | Missing fatha on و | printed mushaf, page 56 |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 277 | 7 | 16:90 | 16 تذكرون | Missing fatha on ن | printed mushaf, page 277 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 310 | 4 | 19:66 (Hafs 67) | 9 يك | Extra damma on ي | printed mushaf, page 310 |
| 494 | 2 | 43:61 (Hafs 62) | 2 يصدنكم | Missing damma on م | printed mushaf, page 494 |
| 550 | 11 | 60:10 | 37 أجورهن | Missing pause sign ج after the word | printed mushaf, page 550 |
| 550 | 12 | 60:10 | 38 ولا | Extra small لا before the word, a shape used nowhere else in the mushafs | the other 19 mushafs |
| 599 | 12 | 100:2 | 1 فالموريات | Missing kasra on ت | printed mushaf, page 599 |

## Ibn Dhakwan 8

ابن ذكوان عن ابن عامر

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 172 | 7 الأعرَاف | 162 | 163 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 585 | Damaged word | شَآءَ in 80:12 | It has a fatha and no imala dot, only here in this mushaf. The word is copied, with its colour, from 80:22 on the same page. Al-Nashr (2:60): Ibn Dhakwan reads شاء with imala wherever it comes |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 3 | 9 | 2:12 (Hafs 13) | 2 قيل | Missing fatha on ل | printed mushaf, page 3 |
| 27 | 1 | 2:176 (Hafs 177) | 8 والمغرب | Missing و before المغرب | King Fahd text of another riwayah; all ten readers have it |
| 72 | 2 | 3:167 | 4 وقيل | Missing fatha on و | printed mushaf, page 72 |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 224 | 14 | 11:28 | 11 رحمة | Missing tanween fath (staggered) on ة | printed mushaf, page 224 |
| 226 | 13 | 11:44 | 14 وقيل | Missing fatha on و | printed mushaf, page 226 |
| 229 | 6 | 11:65 (Hafs 66) | 2 جاء | Printed fatha on ج; should be imala dot on ج | printed mushaf, page 229 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 310 | 4 | 19:66 (Hafs 67) | 9 يك | Extra damma on ي | printed mushaf, page 310 |
| 371 | 5 | 26:92 | 1 وقيل | Missing fatha on و | printed mushaf, page 371 |
| 458 | 9 | 39:3 | 24 فيه | Missing kasra on ه | printed mushaf, page 458 |
| 521 | 5 | 51:15 | 5 وعيون | Missing fatha on و | printed mushaf, page 521 |
| 545 | 6 | 58:22 | 48 حزب | Missing fatha on ب | printed mushaf, page 545 |
| 600 | 9 | 101:8 (Hafs 11) | 2 حامية | The word is in two pieces, in the wrong order | printed mushaf, page 600 |

## Shubah 9

شعبة عن عاصم

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 489 | Mark in the wrong place | The kasra of صراط in 42:53 | The PDF has the word at the start of the fourth line but left its kasra at the end of the third, where Hafs has the word. The other mushafs print the kasra at exactly this place in the word, and the King Fahd Complex text of Shubah has it |
| 604 | Extra mark | A small dot, before the last marker of the mushaf | It belongs to no letter. The PDFs use this shape only five times, and the other mushafs have nothing in the same place |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 335 | 15 | 22:30 | 19 الرجس | Missing fatha on س | King Fahd text |
| 343 | 5 | 23:21 | 6 نسقيكم | Missing shadda on ن | King Fahd text |
| 402 | 8 | 29:49 | 3 آيات | Extra fatha on ي | King Fahd text |
| 443 | 15 | 36:54 | 11 تعملون | Missing fatha on ن | King Fahd text |
| 446 | 15 | 37:23 | 4 فاهدوهم | Missing sukun on م | King Fahd text |
| 446 | 15 | 37:24 | 3 مسئولون | Missing fatha on ن | King Fahd text |
| 523 | 13 | 52:13 | 4 نار | Extra fatha on ر | King Fahd text |
| 523 | 14 | 52:13 | 5 جهنم | Missing fatha on م | King Fahd text |
| 524 | 10 | 52:24 | 6 لؤلؤ | Missing damma on ل | King Fahd text |
| 578 | 12 | 76:4 | 4 سلاسل | Missing kasra on س | King Fahd text |
| 598 | 5 | 97:2 | 2 أدراك | Printed fatha on ر; should be imala dot on ر | King Fahd text |

## Hafs 10

حفص عن عاصم

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 420 | Wrong mark | The fatha of دون in 33:17 becomes a kasra | A misprint, found in Hafs and Ruways only. The other 18 mushafs and the King Fahd Complex text of Hafs have a kasra. The kasra is the shape this mushaf uses under the same letter, at the same place |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 204 | 12 | 9:111 | 11 يقاتلون | Missing fatha on ن | King Fahd text |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text |
| 317 | 1 | 20:77 | 1 ولقد | Missing sukun on د | King Fahd text |
| 335 | 15 | 22:30 | 19 الرجس | Missing fatha on س | King Fahd text |
| 427 | 6 | 33:67 | 8 السبيلا | Extra fatha on لا | King Fahd text |
| 531 | 12 | 55:14 | 1 خلق | Missing fatha on ق | King Fahd text |
| 586 | 1 | 80:41 | 1 ترهقها | Extra damma on ا | King Fahd text |
| 600 | 12 | 102:6 | 1 لترون | Missing shadda on ن | King Fahd text |

## Khalaf 11

خلف عن حمزة

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 131 | Extra mark | The fatha of شاء in 6:35, printed over the imala dot | The word has the imala dot and a fatha at the same place, which are two different readings. The other places of the word in this mushaf have the dot alone. Al-Nashr (2:59): Hamzah reads شاء with imala wherever it comes |
| 531 | Extra mark | A small dot, below the last line | It belongs to no letter. The PDFs use this shape only five times, and the other mushafs have nothing in the same place |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 21 | 1 | 2:135 | 9 ملة | Extra shadda on م | printed mushaf, page 21 |
| 44 | 6 | 2:261 | 17 حبة | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 44 |
| 62 | 2 | 3:93 | 4 حلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 62 |
| 156 | 4 | 7:45 | 8 وهم | Missing fatha on و | printed mushaf, page 156 |
| 157 | 11 | 7:56 | 9 وطمعا | Missing fatha on و | printed mushaf, page 157 |
| 211 | 13 | 10:24 | 30 ليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 211 |
| 282 | 3 | 17:1 | 11 الأقصى | Missing fatha on ص | printed mushaf, page 282 |
| 301 | 9 | 18:69 | 4 شاء | Missing fatha on ء | printed mushaf, page 301 |
| 307 | 8 | 19:32 | 6 شقيا | Extra fatha on ق | printed mushaf, page 307 |
| 323 | 1 | 21:11 | 4 قرية | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 323 |
| 358 | 8 | 24:61 | 19 بيوتكم | Extra kasra on ت, printed twice there | printed mushaf, page 358 |
| 409 | 8 | 30:47 | 5 رسلا | Missing damma on س | printed mushaf, page 409 |
| 441 | 1 | 36:13 | 3 مثلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 441 |
| 459 | 10 | 39:8 | 30 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 459 |
| 550 | 11 | 60:10 | 37 أجورهن | Missing pause sign ج after the word | printed mushaf, page 550 |
| 585 | 15 | 80:40 | 2 يومئذ | Printed tanween kasr (staggered) on ذ; should be tanween kasr (stacked) on ذ | printed mushaf, page 585 |
| 592 | 9 | 88:8 | 2 يومئذ | Printed tanween kasr (stacked) on ذ; should be tanween kasr (staggered) on ذ | printed mushaf, page 592 |

## Khallad 12

خلاد عن حمزة

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 360 | Extra mark | The fatha of شاء in 25:10, printed over the imala dot | The word has the imala dot and a fatha at the same place, which are two different readings. The other places of the word in this mushaf have the dot alone. Al-Nashr (2:59): Hamzah reads شاء with imala wherever it comes |
| 364 | Extra mark | The fatha of شاء in 25:45, printed over the imala dot | The word has the imala dot and a fatha at the same place, which are two different readings. The other places of the word in this mushaf have the dot alone. Al-Nashr (2:59): Hamzah reads شاء with imala wherever it comes |
| 365 | Extra mark | The fatha of شاء in 25:57, printed over the imala dot | The word has the imala dot and a fatha at the same place, which are two different readings. The other places of the word in this mushaf have the dot alone. Al-Nashr (2:59): Hamzah reads شاء with imala wherever it comes |
| 575 | Ayah number in the wrong place | Ayah number 17 in surah 74 goes back before إنه | The number stands after the first word of the next ayah. The other mushafs and the ayah count have it before that word. The line takes the places it has in Hisham, where it has the same letters in the same size |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 14 | 11 | 2:92 | 2 جاءكم | Extra fatha on ج | printed mushaf, page 14 |
| 15 | 10 | 2:98 | 8 وميكال | The ya is drawn with the wrong letter shape, so it joins badly | King Fahd text of another riwayah |
| 43 | 5 | 2:258 | 10 آتاه | Extra fatha on ت | printed mushaf, page 43 |
| 46 | 4 | 2:271 | 13 ويكفر | Missing fatha on و | printed mushaf, page 46 |
| 155 | 14 | 7:43 | 25 جاءت | Missing imala dot on ج | printed mushaf, page 155 |
| 179 | 6 | 8:19 | 21 وأن | Missing fatha on و | printed mushaf, page 179 |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 196 | 14 | 9:61 | 16 ورحمة | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 196 |
| 205 | 15 | 9:117 | 26 رءوف | Missing fatha on ر | printed mushaf, page 205 |
| 214 | 14 | 10:52 | 8 هل | Extra sukun on ل | printed mushaf, page 214 |
| 249 | 10 | 13:4 | 16 ونفضل | Missing fatha on و | printed mushaf, page 249 |
| 278 | 5 | 16:96 | 8 ولنجزين | Missing fatha on ل, and the ya is drawn with the wrong letter shape | printed mushaf, page 278 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 321 | 12 | 20:133 | 8 تأتهم | Printed ت at the start; should be ي | البدور الزاهرة: read with ت only by Nafi, Abu Amr, Yaqub, Hafs and Ibn Jammaz |
| 404 | 12 | 30:4 | 1 في | Missing kasra on ف | printed mushaf, page 404 |
| 432 | 12 | 34:37 | 22 الغرفات | Printed damma on ر; should be sukun on ر | printed mushaf, page 432 |
| 444 | 6 | 36:62 | 4 جبلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 444 |
| 449 | 4 | 37:84 | 2 جاء | Missing imala dot on ج | printed mushaf, page 449 |
| 520 | 6 | 50:40 | 4 وأدبار | Missing fatha on و | printed mushaf, page 520 |
| 574 | 15 | 73:19 | 5 شاء | Missing imala dot on ش | printed mushaf, page 574 |
| 589 | 2 | 83:36 | 2 ثوب | Missing shadda on ث | printed mushaf, page 589 |
| 591 | 10 | 87:1 | 4 الأعلى | Missing fatha on ل | printed mushaf, page 591 |
| 593 | 14 | 89:22 | 1 وجاء | Missing imala dot on ج | printed mushaf, page 593 |
| 595 | 12 | 92:6 | 2 بالحسنى | Missing imala dot on ن | printed mushaf, page 595 |

## Abu al-Harith 13

أبو الحارث عن الكسائي

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 15 | 8 | 2:97 | 17 وبشرى | Missing sukun on ش | printed mushaf, page 15 |
| 21 | 1 | 2:135 | 9 ملة | Extra shadda on م | printed mushaf, page 21 |
| 44 | 6 | 2:261 | 17 حبة | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 44 |
| 89 | 15 | 4:74 | 17 يغلب | Missing kasra on ل | printed mushaf, page 89 |
| 119 | 10 | 5:68 | 30 الكافرين | Missing small alef on ك | printed mushaf, page 119 |
| 146 | 14 | 6:142 | 8 الله | Extra fatha on له | printed mushaf, page 146 |
| 146 | 15 | 6:142 | 9 ولا | Missing fatha on لا | printed mushaf, page 146 |
| 164 | 8 | 7:113 | 4 قالوا | Missing sukun on ا | printed mushaf, page 164 |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 189 | 11 | 9:19 | 1 أجعلتم | Printed sukun on ت and kasra on م and damma on س; should be sukun on م and damma on ت and kasra on س | printed mushaf, page 189 |
| 282 | 3 | 17:1 | 11 الأقصى | Missing fatha on ص | printed mushaf, page 282 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 323 | 1 | 21:11 | 4 قرية | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 323 |
| 341 | 3 | 22:73 | 20 يسلبهم | Missing damma on م | printed mushaf, page 341 |
| 427 | 6 | 33:67 | 8 السبيلا | Extra fatha on لا | King Fahd text of another riwayah |
| 496 | 10 | 44:13 | 5 جاءهم | Missing fatha on ج | printed mushaf, page 496 |
| 564 | 3 | 67:28 | 12 الكافرين | Missing fatha on ك | printed mushaf, page 564 |
| 578 | 13 | 76:4 | 4 سلاسل | Missing kasra on س | printed mushaf, page 578 |

## Al-Duri (from Al-Kisai) 14

الدوري عن الكسائي

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 568 | Extra mark | A small dot, below the last line | It belongs to no letter. The PDFs use this shape only five times, and the other mushafs have nothing in the same place |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 15 | 9 | 2:97 | 17 وبشرى | Missing sukun on ش | printed mushaf, page 15 |
| 21 | 1 | 2:135 | 9 ملة | Extra shadda on م | printed mushaf, page 21 |
| 44 | 6 | 2:261 | 17 حبة | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 44 |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 282 | 3 | 17:1 | 11 الأقصى | Missing fatha on ص | printed mushaf, page 282 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 323 | 1 | 21:11 | 4 قرية | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 323 |
| 427 | 6 | 33:67 | 8 السبيلا | Extra fatha on لا | King Fahd text of another riwayah |
| 496 | 10 | 44:13 | 5 جاءهم | Missing fatha on ج | printed mushaf, page 496 |
| 578 | 13 | 76:4 | 4 سلاسل | Missing kasra on س | printed mushaf, page 578 |
| 594 | 12 | 90:14 | 2 إطعام | Missing fatha on ا | printed mushaf, page 594 |
| 604 | 11 | 114:5 | 2 يوسوس | Missing damma on س | printed mushaf, page 604 |

## Ibn Wardan 15

ابن وردان عن أبي جعفر

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 112 | 5 المَائدة | 20 | 30 |
| 254 | 13 الرَّعد | 36 | 37 |
| 336 | 22 الحج | 20 | 30 |
| 339 | 22 الحج | 58 | 56 |
| 577 | 75 القِيَامة | 17 | 16 |
| 577 | 75 القِيَامة | 18 | 17 |
| 577 | 75 القِيَامة | 19 | 18 |
| 578 | 75 القِيَامة | 20 | 19 |
| 578 | 75 القِيَامة | 21 | 20 |
| 578 | 75 القِيَامة | 22 | 21 |
| 578 | 75 القِيَامة | 23 | 22 |
| 578 | 75 القِيَامة | 24 | 23 |
| 578 | 75 القِيَامة | 25 | 24 |
| 578 | 75 القِيَامة | 26 | 25 |
| 578 | 75 القِيَامة | 27 | 26 |
| 578 | 75 القِيَامة | 28 | 27 |
| 578 | 75 القِيَامة | 29 | 28 |
| 578 | 75 القِيَامة | 30 | 29 |
| 578 | 75 القِيَامة | 31 | 30 |
| 578 | 75 القِيَامة | 32 | 31 |
| 578 | 75 القِيَامة | 33 | 32 |
| 578 | 75 القِيَامة | 34 | 33 |
| 578 | 75 القِيَامة | 35 | 34 |
| 578 | 75 القِيَامة | 36 | 35 |
| 578 | 75 القِيَامة | 37 | 36 |
| 578 | 75 القِيَامة | 38 | 37 |
| 578 | 75 القِيَامة | 39 | 38 |
| 578 | 75 القِيَامة | 40 | 39 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 31 | Damaged word | مَن يَقُولُ in 2:200 | The word من is missing in 2:200, with a blank in its place, and the damma of يقول too. Both words are copied from 2:8 in the same mushaf, where they are whole, and set with equal spaces |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 1 | 3 | 1:3 (Hafs 4) | 2 يوم | Extra kasra on م | printed mushaf, page 1 |
| 19 | 15 | 2:125 (Hafs 126) | 23 قليلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 19 |
| 20 | 15 | 2:133 (Hafs 134) | 8 ولكم | Missing damma on ك | printed mushaf, page 20 |
| 38 | 6 | 2:233 (Hafs 235) | 25 قولا | Missing sukun on و | printed mushaf, page 38 |
| 44 | 7 | 2:261 (Hafs 262) | 3 أموالهم | Missing damma on ه | printed mushaf, page 44 |
| 46 | 4 | 2:270 (Hafs 271) | 13 ويكفر | Missing fatha on و | printed mushaf, page 46 |
| 59 | 5 | 3:72 (Hafs 73) | 12 أن | Missing fatha on ا | printed mushaf, page 59 |
| 65 | 1 | 3:116 | 8 ولا | Missing fatha on و | printed mushaf, page 65 |
| 68 | 2 | 3:142 | 2 حسبتم | Missing sukun on ب | printed mushaf, page 68 |
| 70 | 10 | 3:155 | 17 عنهم | Missing damma on ه | printed mushaf, page 70 |
| 71 | 14 | 3:165 | 7 قلتم | Missing sukun on ل | printed mushaf, page 71 |
| 77 | 3 | 4:1 | 15 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 77 |
| 77 | 11 | 4:5 | 15 قولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 77 |
| 83 | 3 | 4:28 | 5 عنكم | Missing damma on ك | printed mushaf, page 83 |
| 90 | 9 | 4:76 (Hafs 77) | 33 لولا | Missing sukun on و | printed mushaf, page 90 |
| 101 | 12 | 4:145 (Hafs 146) | 2 الذين | Missing fatha on ن | printed mushaf, page 101 |
| 101 | 13 | 4:145 (Hafs 146) | 11 مع | Extra fatha on ع | printed mushaf, page 101 |
| 106 | 4 | 4:175 (Hafs 176) | 36 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 106 |
| 114 | 14 | 5:43 (Hafs 41) | 59 لهم | Missing damma on ه | printed mushaf, page 114 |
| 130 | 12 | 6:26 (Hafs 25) | 30 إلا | Missing kasra on ا | printed mushaf, page 130 |
| 131 | 5 | 6:32 (Hafs 31) | 7 حتى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 138 | 14 | 6:91 (Hafs 90) | 8 لا | Missing shadda on لا | printed mushaf, page 138 |
| 156 | 3 | 7:43 (Hafs 44) | 25 لعنة | Missing fatha on ل | printed mushaf, page 156 |
| 157 | 13 | 7:56 (Hafs 57) | 13 ثقالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 157 |
| 171 | 2 | 7:160 | 8 موسى | Missing small alef on ي | printed mushaf, page 171 |
| 171 | 10 | 7:162 | 5 قولا | Missing sukun on و | printed mushaf, page 171 |
| 173 | 13 | 7:177 | 2 مثلا | Missing fatha on ث | printed mushaf, page 173 |
| 174 | 11 | 7:186 | 7 ويذرهم | Missing fatha on و | printed mushaf, page 174 |
| 179 | 11 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 203 | 8 | 9:103 (Hafs 102) | 17 رحيم | Printed tanween damm (stacked) on م; should be tanween damm (staggered) on م | printed mushaf, page 203 |
| 204 | 15 | 9:112 (Hafs 111) | 32 بايعتم | Missing sukun on ع | printed mushaf, page 204 |
| 224 | 8 | 11:24 | 9 مثلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 224 |
| 233 | 12 | 11:106 | 9 وشهيق | Printed tanween damm (stacked) on ق; should be tanween damm (staggered) on ق | printed mushaf, page 233 |
| 245 | 3 | 12:80 | 7 كبيرهم | Missing damma on ه | printed mushaf, page 245 |
| 258 | 13 | 14:27 (Hafs 24) | 6 مثلا | Missing fatha on ث | printed mushaf, page 258 |
| 263 | 5 | 15:20 | 6 لستم | Missing sukun on س | printed mushaf, page 263 |
| 267 | 8 | 16:1 | 1 أتى | Missing small alef on ي | printed mushaf, page 267 |
| 273 | 9 | 16:61 | 13 إلى | Missing small alef on ي | printed mushaf, page 273 |
| 289 | 2 | 17:67 | 15 أعرضتم | Missing sukun on ض | printed mushaf, page 289 |
| 289 | 9 | 17:71 | 5 بإمامهم | Missing kasra on م | printed mushaf, page 289 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 304 | 6 | 18:98 (Hafs 102) | 14 نزلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 304 |
| 307 | 12 | 19:35 (Hafs 36) | 1 وإن | Missing fatha on و | printed mushaf, page 307 |
| 322 | 10 | 21:7 | 5 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 322 |
| 345 | 10 | 23:53 (Hafs 52) | 1 وإن | Missing fatha on و | printed mushaf, page 345 |
| 349 | 11 | 23:117 (Hafs 116) | 5 لا | Extra madda on لا | printed mushaf, page 349 |
| 359 | 8 | 24:62 (Hafs 64) | 1 ألا | Missing fatha on ا | printed mushaf, page 359 |
| 361 | 6 | 25:16 | 10 مسئولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 361 |
| 363 | 12 | 25:41 | 11 رسولا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 363 |
| 368 | 14 | 26:36 (Hafs 37) | 1 يأتوك | Missing fatha on ك | printed mushaf, page 368 |
| 371 | 15 | 26:111 | 2 أنؤمن | Missing fatha on ا | printed mushaf, page 371 |
| 374 | 9 | 26:173 | 3 مطرا | Missing fatha on م | printed mushaf, page 374 |
| 403 | 1 | 29:53 | 3 ولولا | Missing sukun on و | printed mushaf, page 403 |
| 459 | 10 | 39:9 (Hafs 8) | 30 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 459 |
| 462 | 4 | 39:33 (Hafs 34) | 7 جزاء | Missing damma on و | printed mushaf, page 462 |
| 472 | 8 | 40:45 | 6 وحاق | Missing fatha on ق | printed mushaf, page 472 |
| 475 | 3 | 40:67 | 22 من | Missing fatha on م | printed mushaf, page 475 |
| 528 | 14 | 54:6 | 8 نكر | Printed tanween kasr (stacked) on ر; should be tanween kasr (staggered) on ر | printed mushaf, page 528 |
| 529 | 9 | 54:19 | 2 أرسلنا | Missing sukun on ل | printed mushaf, page 529 |
| 544 | 9 | 58:17 | 5 ولا | Missing fatha on و | printed mushaf, page 544 |
| 556 | 4 | 64:2 | 11 بصير | Printed tanween damm (stacked) on ر; should be tanween damm (staggered) on ر | printed mushaf, page 556 |
| 568 | 10 | 70:3 | 1 من | Missing fatha on ن | printed mushaf, page 568 |
| 576 | 6 | 74:31 | 20 آمنوا | Extra madda on و | printed mushaf, page 576 |
| 589 | 11 | 84:16 | 1 فلا | Extra fatha on لا, printed twice there | printed mushaf, page 589 |
| 595 | 1 | 90:20 | 1 عليهم | Extra damma on ه | printed mushaf, page 594 |
| 603 | 3 | 109:4 | 1 ولا | Missing fatha on و | printed mushaf, page 603 |

## Ibn Jammaz 16

ابن جماز عن أبي جعفر

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 112 | 5 المَائدة | 20 | 30 |
| 254 | 13 الرَّعد | 36 | 37 |
| 336 | 22 الحج | 20 | 30 |
| 339 | 22 الحج | 58 | 56 |
| 577 | 75 القِيَامة | 17 | 16 |
| 577 | 75 القِيَامة | 18 | 17 |
| 577 | 75 القِيَامة | 19 | 18 |
| 578 | 75 القِيَامة | 20 | 19 |
| 578 | 75 القِيَامة | 21 | 20 |
| 578 | 75 القِيَامة | 22 | 21 |
| 578 | 75 القِيَامة | 23 | 22 |
| 578 | 75 القِيَامة | 24 | 23 |
| 578 | 75 القِيَامة | 25 | 24 |
| 578 | 75 القِيَامة | 26 | 25 |
| 578 | 75 القِيَامة | 27 | 26 |
| 578 | 75 القِيَامة | 28 | 27 |
| 578 | 75 القِيَامة | 29 | 28 |
| 578 | 75 القِيَامة | 30 | 29 |
| 578 | 75 القِيَامة | 31 | 30 |
| 578 | 75 القِيَامة | 32 | 31 |
| 578 | 75 القِيَامة | 33 | 32 |
| 578 | 75 القِيَامة | 34 | 33 |
| 578 | 75 القِيَامة | 35 | 34 |
| 578 | 75 القِيَامة | 36 | 35 |
| 578 | 75 القِيَامة | 37 | 36 |
| 578 | 75 القِيَامة | 38 | 37 |
| 578 | 75 القِيَامة | 39 | 38 |
| 578 | 75 القِيَامة | 40 | 39 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 31 | Damaged word | مَن يَقُولُ in 2:200 | The word من is missing in 2:200, with a stray noon after يقول. Both words are copied from 2:8 in the same mushaf, where they are whole, and set with equal spaces |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 1 | 3 | 1:3 (Hafs 4) | 2 يوم | Extra kasra on م | printed mushaf, page 1 |
| 19 | 15 | 2:125 (Hafs 126) | 23 قليلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 19 |
| 20 | 15 | 2:133 (Hafs 134) | 8 ولكم | Missing damma on ك | printed mushaf, page 20 |
| 38 | 6 | 2:233 (Hafs 235) | 25 قولا | Missing sukun on و | printed mushaf, page 38 |
| 44 | 7 | 2:261 (Hafs 262) | 3 أموالهم | Missing damma on ه | printed mushaf, page 44 |
| 46 | 4 | 2:270 (Hafs 271) | 13 ويكفر | Missing fatha on و | printed mushaf, page 46 |
| 59 | 5 | 3:72 (Hafs 73) | 12 أن | Missing fatha on ا | printed mushaf, page 59 |
| 65 | 1 | 3:116 | 8 ولا | Missing fatha on و | printed mushaf, page 65 |
| 68 | 2 | 3:142 | 2 حسبتم | Missing sukun on ب | printed mushaf, page 68 |
| 70 | 10 | 3:155 | 17 عنهم | Missing damma on ه | printed mushaf, page 70 |
| 71 | 14 | 3:165 | 7 قلتم | Missing sukun on ل | printed mushaf, page 71 |
| 77 | 3 | 4:1 | 15 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 77 |
| 77 | 11 | 4:5 | 15 قولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 77 |
| 83 | 3 | 4:28 | 5 عنكم | Missing damma on ك | printed mushaf, page 83 |
| 90 | 9 | 4:76 (Hafs 77) | 33 لولا | Missing sukun on و | printed mushaf, page 90 |
| 101 | 12 | 4:145 (Hafs 146) | 2 الذين | Missing fatha on ن | printed mushaf, page 101 |
| 101 | 13 | 4:145 (Hafs 146) | 11 مع | Extra fatha on ع | printed mushaf, page 101 |
| 106 | 4 | 4:175 (Hafs 176) | 36 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 106 |
| 114 | 14 | 5:43 (Hafs 41) | 59 لهم | Missing damma on ه | printed mushaf, page 114 |
| 130 | 12 | 6:26 (Hafs 25) | 30 إلا | Missing kasra on ا | printed mushaf, page 130 |
| 131 | 5 | 6:32 (Hafs 31) | 7 حتى | Extra madda on ى, which this mushaf does not print elsewhere before a hamza in the next word | King Fahd text of another riwayah |
| 138 | 14 | 6:91 (Hafs 90) | 8 لا | Missing shadda on لا | printed mushaf, page 138 |
| 156 | 3 | 7:43 (Hafs 44) | 25 لعنة | Missing fatha on ل | printed mushaf, page 156 |
| 157 | 13 | 7:56 (Hafs 57) | 13 ثقالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 157 |
| 171 | 2 | 7:160 | 8 موسى | Missing small alef on ي | printed mushaf, page 171 |
| 171 | 10 | 7:162 | 5 قولا | Missing sukun on و | printed mushaf, page 171 |
| 173 | 13 | 7:177 | 2 مثلا | Missing fatha on ث | printed mushaf, page 173 |
| 174 | 11 | 7:186 | 7 ويذرهم | Missing fatha on و | printed mushaf, page 174 |
| 179 | 11 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 203 | 8 | 9:103 (Hafs 102) | 17 رحيم | Printed tanween damm (stacked) on م; should be tanween damm (staggered) on م | printed mushaf, page 203 |
| 204 | 15 | 9:112 (Hafs 111) | 32 بايعتم | Missing sukun on ع | printed mushaf, page 204 |
| 224 | 8 | 11:24 | 9 مثلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 224 |
| 233 | 12 | 11:106 | 9 وشهيق | Printed tanween damm (stacked) on ق; should be tanween damm (staggered) on ق | printed mushaf, page 233 |
| 245 | 3 | 12:80 | 7 كبيرهم | Missing damma on ه | printed mushaf, page 245 |
| 258 | 13 | 14:27 (Hafs 24) | 6 مثلا | Missing fatha on ث | printed mushaf, page 258 |
| 263 | 5 | 15:20 | 6 لستم | Missing sukun on س | printed mushaf, page 263 |
| 267 | 8 | 16:1 | 1 أتى | Missing small alef on ي | printed mushaf, page 267 |
| 273 | 9 | 16:61 | 13 إلى | Missing small alef on ي | printed mushaf, page 273 |
| 289 | 2 | 17:67 | 15 أعرضتم | Missing sukun on ض | printed mushaf, page 289 |
| 289 | 9 | 17:71 | 5 بإمامهم | Missing kasra on م | printed mushaf, page 289 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 304 | 6 | 18:98 (Hafs 102) | 14 نزلا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 304 |
| 307 | 12 | 19:35 (Hafs 36) | 1 وإن | Missing fatha on و | printed mushaf, page 307 |
| 322 | 10 | 21:7 | 5 رجالا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 322 |
| 345 | 10 | 23:53 (Hafs 52) | 1 وإن | Missing fatha on و | printed mushaf, page 345 |
| 349 | 11 | 23:117 (Hafs 116) | 5 لا | Extra madda on لا | printed mushaf, page 349 |
| 359 | 8 | 24:62 (Hafs 64) | 1 ألا | Missing fatha on ا | printed mushaf, page 359 |
| 361 | 6 | 25:16 | 10 مسئولا | Printed tanween fath (stacked) on لا; should be tanween fath (staggered) on لا | printed mushaf, page 361 |
| 363 | 12 | 25:41 | 11 رسولا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 363 |
| 368 | 14 | 26:36 (Hafs 37) | 1 يأتوك | Missing fatha on ك | printed mushaf, page 368 |
| 371 | 15 | 26:111 | 2 أنؤمن | Missing fatha on ا | printed mushaf, page 371 |
| 374 | 9 | 26:173 | 3 مطرا | Missing fatha on م | printed mushaf, page 374 |
| 403 | 1 | 29:53 | 3 ولولا | Missing sukun on و | printed mushaf, page 403 |
| 459 | 10 | 39:9 (Hafs 8) | 30 قليلا | Printed tanween fath (staggered) on لا; should be tanween fath (stacked) on لا | printed mushaf, page 459 |
| 462 | 4 | 39:33 (Hafs 34) | 7 جزاء | Missing damma on و | printed mushaf, page 462 |
| 472 | 8 | 40:45 | 6 وحاق | Missing fatha on ق | printed mushaf, page 472 |
| 475 | 3 | 40:67 | 22 من | Missing fatha on م | printed mushaf, page 475 |
| 528 | 14 | 54:6 | 8 نكر | Printed tanween kasr (stacked) on ر; should be tanween kasr (staggered) on ر | printed mushaf, page 528 |
| 529 | 9 | 54:19 | 2 أرسلنا | Missing sukun on ل | printed mushaf, page 529 |
| 544 | 9 | 58:17 | 5 ولا | Missing fatha on و | printed mushaf, page 544 |
| 556 | 4 | 64:2 | 11 بصير | Printed tanween damm (stacked) on ر; should be tanween damm (staggered) on ر | printed mushaf, page 556 |
| 568 | 10 | 70:3 | 1 من | Missing fatha on ن | printed mushaf, page 568 |
| 576 | 6 | 74:31 | 20 آمنوا | Extra madda on و | printed mushaf, page 576 |
| 589 | 11 | 84:16 | 1 فلا | Extra fatha on لا, printed twice there | printed mushaf, page 589 |
| 595 | 1 | 90:20 | 1 عليهم | Extra damma on ه | printed mushaf, page 594 |
| 603 | 3 | 109:4 | 1 ولا | Missing fatha on و | printed mushaf, page 603 |

## Ruways 17

رويس عن يعقوب

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 34 | 2 البَقَرَة | 216 | 219 |
| 91 | 4 النِّسَاء | 790 | 79 |
| 181 | 8 الأنفَال | 26 | 36 |
| 309 | 19 مَريَم | 590 | 59 |
| 373 | 26 الشعراء | 1390 | 139 |
| 460 | 39 الزُّمَر | 190 | 19 |
| 462 | 39 الزُّمَر | 27 | 37 |
| 485 | 42 الشُّوري | 180 | 18 |
| 527 | 53 النَّجم | 27 | 28 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 122 | Ayah number in the wrong place | Ayah number 92 in surah 5 goes back before يأيها | The number stands after the first word of the next ayah. The other mushafs and the ayah count have it before that word. It is the end of the line, so the two only change places, with the same spaces |
| 420 | Wrong mark | The fatha of دون in 33:17 becomes a kasra | A misprint, found in Hafs and Ruways only. The other 18 mushafs and the King Fahd Complex text of Hafs have a kasra. The kasra is the shape this mushaf uses under the same letter, at the same place |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 32 | 2 | 2:203 | 10 فلا | Missing fatha on ف | printed mushaf, page 32 |
| 37 | 3 | 2:230 (Hafs 231) | 25 هزوا | Missing damma on ز | printed mushaf, page 37 |
| 46 | 4 | 2:272 (Hafs 271) | 13 ويكفر | Missing fatha on و | printed mushaf, page 46 |
| 125 | 12 | 5:110 (Hafs 107) | 14 الأوليان | The ya is drawn with the wrong letter shape, so it joins badly | King Fahd text of another riwayah |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 225 | 5 | 11:31 | 10 ولا | Missing fatha on و | printed mushaf, page 225 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 427 | 6 | 33:67 | 8 السبيلا | Extra fatha on لا | King Fahd text of another riwayah |
| 435 | 14 | 35:12 (Hafs 11) | 22 معمر | Extra fatha on ر | printed mushaf, page 435 |
| 435 | 15 | 35:12 (Hafs 11) | 23 ولا | Missing fatha on لا | printed mushaf, page 435 |
| 512 | 3 | 48:10 | 23 فسيؤتيه | Printed ن after س; should be ي | البدور الزاهرة and النشر: of the narrators of Yaqub, only Rawh reads it with ن |
| 530 | 2 | 54:30 | 4 ونذر | Missing damma on ذ | printed mushaf, page 530 |
| 530 | 9 | 54:39 | 3 ونذر | Missing damma on ذ | printed mushaf, page 530 |
| 531 | 6 | 55:1 (Hafs 2) | 1 علم | Missing fatha on ع | printed mushaf, page 531 |
| 549 | 8 | 60:3 | 4 ولا | Missing fatha on لا | printed mushaf, page 549 |
| 555 | 12 | 63:10 | 13 لولا | Missing sukun on و | printed mushaf, page 555 |

## Rawh 18

روح عن يعقوب

**Misprinted ayah numbers, corrected**

| Page | Surah | Printed | Right |
|---|---|---|---|
| 34 | 2 البَقَرَة | 216 | 219 |
| 181 | 8 الأنفَال | 26 | 36 |
| 309 | 19 مَريَم | 590 | 59 |
| 373 | 26 الشعراء | 1390 | 139 |
| 460 | 39 الزُّمَر | 190 | 19 |
| 462 | 39 الزُّمَر | 27 | 37 |
| 485 | 42 الشُّوري | 180 | 18 |
| 527 | 53 النَّجم | 27 | 28 |

**Found first, corrected**

| Page | Kind | What | Why |
|---|---|---|---|
| 18 | Mark in the wrong place | The sukun of لهم in 2:114 | The PDF prints it between the word and the next one, and stores it with the next word. Everywhere else on this page the sukun stands at exactly the place of its meem |
| 477 | Extra mark | A small dot, inside 41:5, after وفي | It belongs to no letter. The PDFs use this shape only five times, and the other mushafs have nothing in the same place |

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 32 | 2 | 2:203 | 10 فلا | Missing fatha on ف | printed mushaf, page 32 |
| 37 | 3 | 2:230 (Hafs 231) | 25 هزوا | Missing damma on ز | printed mushaf, page 37 |
| 46 | 4 | 2:272 (Hafs 271) | 13 ويكفر | Missing fatha on و | printed mushaf, page 46 |
| 120 | 10 | 5:78 (Hafs 75) | 9 من | Two words in the wrong order (written من قبله) | printed mushaf, page 120 |
| 125 | 12 | 5:110 (Hafs 107) | 14 الأوليان | The ya is drawn with the wrong letter shape, so it joins badly | King Fahd text of another riwayah |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 225 | 5 | 11:31 | 10 ولا | Missing fatha on و | printed mushaf, page 225 |
| 289 | 14 | 17:75 | 2 لأذقناك | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 304 | 6 | 18:103 (Hafs 102) | 13 للكافرين | Extra shadda on ل | printed mushaf, page 304 |
| 345 | 2 | 23:44 | 8 أمة | Printed fatha on ا; should be damma on ا | printed mushaf, page 345 |
| 358 | 14 | 24:61 | 69 طيبة | Extra fatha on ة | printed mushaf, page 358 |
| 358 | 15 | 24:61 | 70 كذلك | Missing fatha on ك | printed mushaf, page 358 |
| 375 | 15 | 26:205 (Hafs 206) | 5 يوعدون | Missing fatha on ن | printed mushaf, page 375 |
| 405 | 11 | 30:11 | 8 ترجعون | Printed ت at the start; should be ي | النشر: Abu Amr, Shubah and Rawh read it with ي |
| 427 | 6 | 33:67 | 8 السبيلا | Extra fatha on لا | King Fahd text of another riwayah |
| 442 | 1 | 36:27 (Hafs 28) | 8 جند | Two words in the wrong order (written من جند) | printed mushaf, page 442 |
| 453 | 14 | 38:14 (Hafs 15) | 3 هؤلاء | Extra fatha on ء and shadda on ء | printed mushaf, page 453 |
| 530 | 2 | 54:30 | 4 ونذر | Missing damma on ذ | printed mushaf, page 530 |
| 530 | 9 | 54:39 | 3 ونذر | Missing damma on ذ | printed mushaf, page 530 |
| 531 | 6 | 55:1 (Hafs 2) | 1 علم | Missing fatha on ع | printed mushaf, page 531 |
| 549 | 8 | 60:3 | 4 ولا | Missing fatha on لا | printed mushaf, page 549 |
| 555 | 12 | 63:10 | 13 لولا | Missing sukun on و | printed mushaf, page 555 |

## Ishaq and Idris 19

إسحاق وإدريس عن خلف العاشر

**Found in stages 7 and 7.5, corrected**

| Page | Line | Ayah | Word | Mistake | Source |
|---|---|---|---|---|---|
| 15 | 9 | 2:97 | 17 وبشرى | Missing sukun on ش | printed mushaf, page 15 |
| 21 | 1 | 2:135 | 9 ملة | Extra shadda on م | printed mushaf, page 21 |
| 44 | 6 | 2:261 | 17 حبة | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 44 |
| 104 | 13 | 4:170 | 4 جاءكم | Extra fatha on ج | printed mushaf, page 104 |
| 119 | 11 | 5:68 | 30 الكافرين | Missing small alef on ك | printed mushaf, page 119 |
| 155 | 14 | 7:43 | 25 جاءت | Missing imala dot on ج | printed mushaf, page 155 |
| 179 | 10 | 8:23 | 6 لأسمعهم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 282 | 3 | 17:1 | 11 الأقصى | Missing fatha on ص | printed mushaf, page 282 |
| 292 | 8 | 17:100 | 9 لأمسكتم | The fatha of the hamza is printed inside the hamza; it should be above it | King Fahd text of another riwayah |
| 311 | 13 | 19:92 | 6 ولدا | Printed tanween fath (staggered) on د; should be tanween fath (stacked) on د | printed mushaf, page 311 |
| 321 | 15 | 20:135 | 11 اهتدى | Printed fatha on د; should be small alef on ي and imala dot on د | printed mushaf, page 321 |
| 323 | 1 | 21:11 | 4 قرية | Printed tanween kasr (stacked) on ة; should be tanween kasr (staggered) on ة | printed mushaf, page 323 |
| 434 | 14 | 35:3 | 21 تؤفكون | Missing fatha on ن | printed mushaf, page 434 |
| 593 | 1 | 88:23 | 4 وكفر | Missing fatha on و | printed mushaf, page 592 |

## Not mistakes: marks moved to match

The PDF is right here. The owner asked for the mark to stand where the other mushafs have it.

| Mushaf | Page | Line | Ayah | Change |
|---|---|---|---|---|
| Hisham | 27 | 1 | 2:176 | The kasra of ب stands where the other mushafs have it |
| Ibn Dhakwan | 27 | 1 | 2:176 | The kasra of ب stands where the other mushafs have it |

## Looked at and left as printed

These looked wrong to a script. Each was drawn and looked at, and was found right, so nothing changes:

- Hafs 33:66, word 11. Khalaf and Ruways 76:15, word 8. Qalun 27:87, word 17. Al-Asbahani 18:57.
- Tanween in 2:163, 5:115, 9:106, 12:53 and 53:50.
- Abu al-Harith and al-Duri from al-Kisai 7:26: the fatha is in its place on the page. The file only stores it with the next word.
- Ibn Dhakwan 3:184, word 10, and 57:26, word 4: the fatha of the waw is printed, as a rare shape. The first was found by the owner.
- Khalaf 2:100: the word that seemed missing is at the end of the line before.

## Oddities in the files

These are not mistakes a reader can see, but they matter to anyone who works with the PDFs:

- Ibn Dhakwan, page 525: two versions of the same letters are embedded under one font name. The converter keeps them apart.
- Some words are drawn touching the next word or the ayah number, 48 of them so closely that they cannot be told apart. The app leaves these without a match.
