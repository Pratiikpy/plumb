import { chromium } from 'playwright';
import path from 'path';
import { fileURLToPath } from 'url';
const __dirname = path.dirname(fileURLToPath(import.meta.url));

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
  for (const name of ['title', 'closing']) {
    await page.goto('file://' + path.join(__dirname, 'cards', `${name}.html`), { waitUntil: 'load' });
    await page.waitForTimeout(400);
    await page.screenshot({ path: path.join(__dirname, 'cards', `${name}.png`) });
    console.log('rendered', name);
  }
  await browser.close();
})();
