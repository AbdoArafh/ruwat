# Our font

Drawn by us: a letter is stored as the movement of a chisel pen, and the program works out the ink. To correct a letter, move the pen. No other font is used.

The style follows the naskh of the 1405 AH Madinah mushaf. The width and the angle of the pen and the proportions of the letters were measured from it. Its outlines are not copied or stored here.

How the pen is handled was learned from the beginners' naskh copybook of Alkhattat, taken from the copybook of the calligrapher Mukhtar Alam: which strokes end on the corner of the nib, how the dot stands, and how many dots each letter measures. Its pictures are not copied or stored here.

- `pen.py`: the pen. One width, held at one angle unless the hand turns it. Thick and thin come from the direction of the movement, and from lifting the pen to write with its corner.
- `letters.py`: how the pen moves in each letter. All the letters standing alone, 32 forms.
- `sheet.py`: draws all of them in `sheet.png`.

Still to draw: the joined forms, the marks, the wide forms that fill a line, and the signs of each riwayah. How soft the edges of the ink are will be chosen at the end. The font is not in any app yet.
