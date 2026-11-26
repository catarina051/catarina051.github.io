// uso: node shot.js <url> <pasta-saida> [pdf]
const { chromium } = require('playwright');
(async () => {
  const [url, outDir, pdf] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [name, w] of [['desktop', 1280], ['mobile', 390]]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.goto(url, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(name, 'scrollWidth', sw, 'height', await p.evaluate(() => document.body.scrollHeight));
    await p.screenshot({ path: `${outDir}/manual-${name}.png`, fullPage: true });
    const errs = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src));
    if (errs.length) console.log('broken', errs);
    if (name === 'desktop' && pdf) await p.pdf({ path: pdf, format: 'A4', printBackground: true });
  }
  await b.close();
})();
