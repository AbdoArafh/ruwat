// Writes the words of every mushaf, split exactly as the web app splits them. Needs Playwright.
//   node words_dump.js BUILD_FOLDER OUTPUT_FOLDER [places]
// OUTPUT/BOOK.json: per ayah [surah, place in the Hafs count, number, [[shape, ...], ...]] (one list per word)
// With `places`, every shape is [shape, x, y]: page_letters.py needs them to read the letters in order.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , build, out, places] = process.argv, books = [1, 2, 21, ...Array.from({ length: 17 }, (_, i) => i + 3)];
const server = http.createServer((q, r) => {
  const name = path.join(build, q.url === '/' ? 'index.html' : decodeURI(q.url.split('?')[0]));
  if (!fs.existsSync(name)) return r.writeHead(404).end();
  let body = fs.readFileSync(name);
  if (name.endsWith('app.js')) body = String(body).trimEnd().slice(0, -1) + '\nwindow.D={linesOf,realOf,ayatOf}}';
  r.setHeader('content-type', { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' }[path.extname(name)] || 'application/octet-stream');
  r.end(body);
}).listen(0, async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  await Promise.all([0, 1, 2, 3].map(async part => {
    const page = await browser.newPage();
    await page.goto(`http://localhost:${server.address().port}`);
    await page.waitForFunction(() => { try { return D.ayatOf(10).all.length } catch { return 0 } });
    for (const b of books.filter((_, i) => i % 4 === part)) {
      fs.writeFileSync(path.join(out, b + '.json'), await page.evaluate(async ([b, places]) => {
        const all = [];
        for (const [o, a] of D.ayatOf(b).all.entries()) all.push([a.s, a.v, a.n, (await D.realOf(b, o)).map(w => {
          // some marks are printed twice, a hair apart, to look bolder
          const once = [];
          for (let i = 0; i < w.L.length; i += 4) {
            const [c, x, y] = w.L.slice(i, i + 3);
            if (!once.some(q => q[0] === c && Math.abs(q[1] - x) < 60 && Math.abs(q[2] - y) < 60)) once.push([c, x, y]);
          }
          return places ? once : once.map(q => q[0]);
        })]);
        return JSON.stringify(all);
      }, [b, places]));
    }
  }));
  await browser.close();
  server.close();
});
