// uso: node render.js in.svg out.png [scale] [w h]
const { chromium } = require('playwright');
(async () => {
  const fs = require('fs');
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  for (const j of jobs) {
    const p = await b.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.scale || 1 });
    const svg = fs.readFileSync(j.in, 'utf8');
    await p.setContent(`<html><body style="margin:0;background:${j.bg||'transparent'}">${svg.replace('<svg ', '<svg style="display:block;width:'+j.w+'px;height:'+j.h+'px" ')}</body></html>`);
    await p.screenshot({ path: j.out, omitBackground: !j.bg });
    await p.close();
  }
  await b.close();
})();
