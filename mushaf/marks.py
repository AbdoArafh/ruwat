"""Removes marks that the PDFs print in the wrong place. Only marks listed in marks.json, each approved by the
project owner. Anything that is not exactly as listed stops the conversion.
"""
import json, pathlib

LIST = json.loads((pathlib.Path(__file__).parent / "marks.json").read_text(encoding="utf-8"))


def fix(books):
    for w in LIST["remove"]:
        glyphs = books[w["book"]][w["page"] - 1][2]
        found = [i for i, g in enumerate(glyphs) if g[0] == bytes.fromhex(w["shape"]) and g[1:3] == (w["x"], w["y"])]
        assert len(found) == 1, ("not as listed", w, len(found))
        del glyphs[found[0]]
    print(len(LIST["remove"]), "stray marks removed")
