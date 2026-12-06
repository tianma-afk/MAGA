// Render v2 100-question accuracy SVG charts to crisp 2x PNGs.
import { mkdirSync } from 'node:fs';
import { resolve } from 'node:path';
import { chromium } from '../web/node_modules/playwright/index.mjs';

const charts = ['v2-ndcg8', 'v2-aspect8', 'v2-recall8', 'v2-hit8'];
const out = resolve('docs/evaluation/charts/png');
mkdirSync(out, { recursive: true });

const browser = await chromium.launch({ channel: 'msedge', headless: true });
const context = await browser.newContext({
  viewport: { width: 900, height: 460 },
  deviceScaleFactor: 2,
});
const page = await context.newPage();
for (const name of charts) {
  const source = resolve(`docs/evaluation/charts/${name}.svg`);
  await page.goto(`file:///${source.replace(/\\/g, '/')}`);
  await page.waitForTimeout(250);
  await page.screenshot({
    path: `${out}/${name}.png`,
    clip: { x: 0, y: 0, width: 880, height: 440 },
  });
  console.log('rendered', `${out}/${name}.png`);
}
await browser.close();
