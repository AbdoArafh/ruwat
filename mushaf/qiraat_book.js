// Finds which printed page of the qiraat section of Al-Mawsuah al-Quraniyyah has which ayah, and writes
// shared/qiraat_book.json: page numbers only, no text.   node mushaf/qiraat_book.js [SAVED_PAGES.json]
// The pages come from the official Quranpedia API (https://api.quranpedia.net/api-docs). They are read once here, and
// are kept only in the file you name, outside this repository.
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..');
const code = fs.readFileSync(path.join(root, 'apps/web/book.js'), 'utf8').split('// ---- end of the shared part ----')[0];
const { joinP, partOf, headsOf, onAyah } = new Function(code + ';return {joinP,partOf,headsOf,onAyah}')();
const BOOK = 335, RANGE = [[5, 43, 1e9], [6, 17, 1e9]]; // volume, first page, last page
(async () => {
  const keep = process.argv[2];
  let pages;
  if (keep && fs.existsSync(keep)) pages = JSON.parse(fs.readFileSync(keep));
  else {
    pages = [];
    for (const [volume, from] of RANGE) for (let page = 1, last = 1; page <= last; page++) {
      const r = await fetch(`https://api.quranpedia.net/v2/books/${BOOK}/passages?volume=${volume}&from_page=${from}&per_page=100&page=${page}`);
      if (!r.ok) throw Error(r.status);
      const d = await r.json();
      last = d.meta.last_page; pages.push(...d.data.map(p => [p.volume, p.page, p.text]));
      await new Promise(r => setTimeout(r, 300));
    }
    if (keep) fs.writeFileSync(keep, JSON.stringify(pages));
  }
  // Some printed page numbers have digits too many, such as 852 for 85. Each fits exactly one gap, and goes there.
  const known = new Set(pages.map(p => p[0] + '/' + p[1])), place = new Map(), odd = [];
  for (const p of pages) {
    let n = p[1];
    if (n > 600) { const s = String(n), fits = [2, 3].map(k => +s.slice(0, k)).filter(k => k < n && !known.has(p[0] + '/' + k) && known.has(p[0] + '/' + (k - 1)) && known.has(p[0] + '/' + (k + 1))); if (fits.length !== 1) throw Error('where does page ' + n + ' go?'); n = fits[0]; odd.push(p[1] + ' is ' + n); }
    place.set(p, n);
  }
  pages.sort((a, b) => a[0] - b[0] || place.get(a) - place.get(b));
  console.log('page numbers with digits too many:', odd.join(', '));
  for (const [i, p] of pages.entries()) if (i && p[0] === pages[i - 1][0] && place.get(p) <= place.get(pages[i - 1])) throw Error('two answers for one page ' + p.slice(0, 2));
  const ayat = JSON.parse(fs.readFileSync(path.join(root, 'shared/search.json'))).ayat.map(s => s.map(a => a.replace(/\/\S+/g, '')));
  let whole = '';
  const starts = pages.map(p => { const next = joinP(whole ? [whole, p[2]] : [p[2]]); const at = next.length - p[2].trim().length; whole = next; return at; });
  const pageAt = x => { let i = pages.length - 1; while (starts[i] > x) i--; return i; };
  const out = [], bad = [], none = []; let count = 0, renamed = 0, longest = 0, repair = 0;
  for (let s = 1; s <= 114; s++) {
    const text = partOf(whole, s), base = whole.indexOf(text), rows = [];
    if (!new RegExp(`^- *${s} *- *(سورة|فاتحة)`).test(text)) { none.push(s); out.push([]); continue; }
    const h = headsOf(text, ayat[s - 1]);
    h.forEach((m, i) => {
      // the last heading of a volume ends with it: the next volume opens with its own front pages
      const a = pageAt(base + m.at), ends = pages.findIndex((p, j) => j > a && p[0] !== pages[a][0]);
      const end = Math.min(h[i + 1]?.at ?? text.length, ends < 0 ? Infinity : starts[ends] - base), z = pageAt(base + end - 2), n = z - a + 1;
      count++; renamed += m.f !== m.n; longest = Math.max(longest, n);
      // the app sees only these pages; it must find the same words
      const want = text.slice(m.at, end).replace(/^[\d\s،,]+- */, '').trim();
      const got = onAyah(joinP(pages.slice(a, z + 1).map(p => p[2])), s, ayat[s - 1], m.f);
      if (!got.includes(want)) bad.push(`${s}:${m.f} p${pages[a][1]} got ${got.length}`);
      // the pages, as runs of [first number, how many]
      const runs = [];
      for (const p of pages.slice(a, z + 1)) { const r = runs.at(-1); if (r && p[1] <= 600 && r[0] <= 600) r[1]++; else runs.push([p[1], 1]); }
      rows.push([m.f, m.l, pages[a][0], ...runs.flat()]);
    });
    out.push(rows);
  }
  console.log(`${pages.length} printed pages, ${count} headings, ${renamed} with another number than printed, up to ${longest} pages each`);
  console.log('surahs not in the book:', none.join(' ') || 'none', '| not the same from its own pages:', bad.length, bad.slice(0, 20).join(' ; '));
  if (process.env.SHOW) for (let s = 1; s <= 114; s++) if (out[s - 1].length) { const t = partOf(whole, s), h = headsOf(t, ayat[s - 1]); h.forEach((m, i) => { if (m.f !== m.n) console.log(s, m.n, '->', m.f, t.slice(m.at, m.at + 60).replace(/\n/g, ' ')); const len = (h[i + 1]?.at ?? t.length) - m.at; if (len > 3500) console.log('long', s, m.f, len); }); }
  fs.writeFileSync(path.join(root, 'shared/qiraat_book.json'), JSON.stringify({ book: BOOK, surahs: out }));
})();
