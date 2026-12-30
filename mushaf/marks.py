"""Puts back marks that the PDFs print away from their word, and removes stray dots. Only marks listed in marks.json, each approved by the
project owner. The mark itself is not changed. Anything that is not exactly as listed stops the conversion.
"""
import json, pathlib

LIST = json.loads((pathlib.Path(__file__).parent / "marks.json").read_text(encoding="utf-8"))


def fix(books):
    for w in LIST["move"]:
        glyphs = books[w["book"]][w["page"] - 1][2]
        at = lambda shape, place: [i for i, g in enumerate(glyphs) if g[0] == bytes.fromhex(shape) and list(g[1:3]) == place]
        mark, letter = at(w["shape"], w["from"]), at(w["before"], w["to"])
        assert len(mark) == len(letter) == 1 and glyphs[mark[0]][3] == glyphs[letter[0]][3], ("not as listed", w, mark, letter)
        g, next_ = glyphs[mark[0]], glyphs[letter[0]]
        glyphs.remove(g)
        glyphs.insert(glyphs.index(next_), (g[0], *w["to"], *g[3:]))
    for w in LIST["remove"]:
        glyphs = books[w["book"]][w["page"] - 1][2]
        dot = [g for g in glyphs if g[0] == bytes.fromhex(w["shape"]) and list(g[1:3]) == w["at"]]
        assert len(dot) == 1, ("not as listed", w, dot)
        glyphs.remove(dot[0])
    print(len(LIST["move"]), "marks put back,", len(LIST["remove"]), "stray dots removed")
