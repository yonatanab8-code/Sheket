// Renders the HTML files from make_html.py to JPEG. Input on stdin: "<html> <out.jpg>" per line.
// Playwright path: global install in the Higgsfield sandbox; falls back to a local require.
let pw;
try { pw = require('/usr/local/lib/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const lines = require('fs').readFileSync(0, 'utf8').trim().split('\n').map(l => l.split(' '));
(async () => {
  const b = await pw.chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [h, o] of lines) {
    await pg.goto('file://' + h);
    await pg.evaluate('document.fonts.ready');
    await pg.waitForTimeout(300);
    await pg.screenshot({ path: o, type: 'jpeg', quality: 92 });
  }
  await b.close();
})();
