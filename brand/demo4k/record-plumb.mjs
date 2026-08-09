// Records a single continuous 4K take of the Plumb product demo, paced for
// genuine comprehension (a stranger should understand CVI/CVA and the refusal
// thesis from this alone) rather than a fast polished scroll-through.
// Recipe: Playwright recordVideo at native 1600x900 (dSF 1) -> ffmpeg lanczos upscale to
// 3840x2160 afterward (recordVideo ignores deviceScaleFactor/CSS zoom entirely — see the
// merit-4k-recording-playbook.md this is adapted from).
import { chromium } from 'playwright';
import fs from 'fs';
import {
  CURSOR_INIT, naturalMove, naturalClick, naturalHover, naturalType, smoothScroll, sleep,
} from './lib/demo-lib.mjs';

const BASE = 'https://plumb.vercel.app';
const GH = 'https://github.com/Pratiikpy/plumb';
const OUTDIR = 'C:/Users/prate/cleanverse/brand/demo4k/output';
fs.mkdirSync(OUTDIR, { recursive: true });

const results = [];
function mark(id, ok, note) {
  results.push({ id, ok, note: note || '' });
  console.log(`[${ok ? 'OK  ' : 'FAIL'}] ${id}${note ? ' :: ' + note : ''}`);
}
async function seg(id, fn) {
  const t0 = Date.now();
  try { await fn(); mark(id, true, `${((Date.now() - t0) / 1000).toFixed(1)}s performed`); }
  catch (e) { mark(id, false, (e && e.message || String(e)).slice(0, 200)); }
}
async function gotoPage(page, url, opts = {}) {
  await page.goto(url, { waitUntil: opts.waitUntil || 'domcontentloaded', timeout: 45000 });
  await sleep(opts.settle ?? 900);
}
async function waitVisible(page, selector, timeoutMs = 15000) {
  const loc = page.locator(selector).first();
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try { if (await loc.isVisible()) return loc; } catch {}
    await sleep(300);
  }
  return null;
}
async function scrollToLocator(page, loc, toY = 260, durMs = 1500) {
  const box = await loc.boundingBox();
  if (!box) return false;
  await smoothScroll(page, box.y - toY, durMs);
  return true;
}

(async () => {
  const browser = await chromium.launch({ headless: true });
  const ctx = await browser.newContext({
    viewport: { width: 1600, height: 900 },
    deviceScaleFactor: 1,
    recordVideo: { dir: OUTDIR, size: { width: 1600, height: 900 } },
  });
  await ctx.addInitScript(CURSOR_INIT);
  const page = await ctx.newPage();

  const segLog = [];
  const t00 = Date.now();
  const segMark = (id, phase) => segLog.push({ id, phase, t: (Date.now() - t00) / 1000 });
  // Capture the real on-screen box of a zoom target at the moment it's on camera —
  // needed so the ffmpeg punch-in crops the actual rendered position, not a guess.
  async function boxMark(id, loc) {
    const box = await loc.boundingBox().catch(() => null);
    segLog.push({ id, phase: 'box', t: (Date.now() - t00) / 1000, box });
  }

  // ---------------------------------------------------------------
  // 1. Hero — the thesis + the live ledger, on load, real chain read
  // ---------------------------------------------------------------
  segMark('01-hero', 'start');
  await seg('01-hero', async () => {
    await gotoPage(page, BASE, { settle: 1800 });
    const h1 = await waitVisible(page, 'h1', 8000);
    segMark('cap-thesis-1', 'point');
    if (h1) await naturalHover(page, h1, 3000);
    segMark('cap-thesis-2', 'point');
    await sleep(2400);
    segMark('cap-why', 'point');
    await sleep(2800);
    const statsLoc = await waitVisible(page, '#stats', 8000);
    if (statsLoc) {
      await scrollToLocator(page, statsLoc, 220, 1400);
      segMark('cap-stats', 'point');
      await naturalHover(page, statsLoc, 3400);
    }
    const rowsTable = await waitVisible(page, '#rows', 8000);
    if (rowsTable) {
      await scrollToLocator(page, rowsTable, 200, 1300);
      const refusedRow = page.locator('#rows tr', { hasText: 'Refused' }).first();
      if (await refusedRow.count() > 0) {
        segMark('cap-refused-row', 'point');
        segMark('zoom-refused-row', 'point');
        await naturalHover(page, refusedRow, 1200);
        await boxMark('zoom-refused-row', refusedRow);
        await sleep(2400);
        segMark('zoom-refused-row', 'end');
      } else await sleep(2000);
    }
  });
  segMark('01-hero', 'end');

  // ---------------------------------------------------------------
  // 2. README on GitHub — the badges, quick-link bar (short flash, not a scroll)
  // ---------------------------------------------------------------
  segMark('02-readme', 'start');
  await seg('02-readme', async () => {
    await gotoPage(page, GH, { waitUntil: 'load', settle: 1400 });
    const badge = await waitVisible(page, '#readme img, article.markdown-body img', 8000);
    if (badge) {
      await scrollToLocator(page, badge, 260, 1000);
      segMark('cap-readme', 'point');
      await naturalHover(page, badge, 2400);
    }
  });
  segMark('02-readme', 'end');

  // ---------------------------------------------------------------
  // 3. /proof — one continuous downward scroll through the CVI·CVA money segment.
  //    Page DOM order is refusal -> kinds -> honesty -> register -> evidence ->
  //    cva -> cvi -> ruler -> archive -> txs. Follow that order (no jumping around).
  //    This is the heart of the video — CVI·CVA is 30% of the judging rubric, and
  //    a stranger needs both terms actually explained, not assumed. Generous holds.
  // ---------------------------------------------------------------
  segMark('03-proof', 'start');
  await seg('03-proof', async () => {
    await gotoPage(page, `${BASE}/proof`, { settle: 1400 });
    const refusal = await waitVisible(page, '#refusal', 8000);
    if (refusal) {
      segMark('cap-refusal-1', 'point');
      await naturalHover(page, refusal.locator('h2').first(), 3200);
      segMark('cap-refusal-2', 'point');
      await sleep(3400);
    }

    const cva = await waitVisible(page, '#cva', 8000);
    if (cva) {
      await scrollToLocator(page, cva, 200, 2200);
      segMark('cap-cva-1', 'point');
      await naturalHover(page, cva.locator('h2').first(), 2600);
      segMark('cap-cva-2', 'point');
      segMark('zoom-cva', 'point');
      const cvaProofCard = cva.locator('.card').nth(1); // "Verified on chain" — totalSupply
      if (await cvaProofCard.count() > 0) {
        await naturalHover(page, cvaProofCard, 1200);
        await boxMark('zoom-cva', cvaProofCard);
        await sleep(2200);
      } else await sleep(3000);
      segMark('zoom-cva', 'end');
    }

    const cvi = await waitVisible(page, '#cvi', 8000);
    if (cvi) {
      await scrollToLocator(page, cvi, 200, 1800);
      segMark('cap-cvi-1', 'point');
      await naturalHover(page, cvi.locator('h2').first(), 2600);
      segMark('cap-cvi-2', 'point');
      segMark('zoom-cvi', 'point');
      const cviCode = cvi.locator('code', { hasText: '0xbA82D189' }).first();
      if (await cviCode.count() > 0) {
        await naturalHover(page, cviCode, 1200);
        await boxMark('zoom-cvi', cviCode);
        await sleep(2200);
      } else await sleep(3000);
      segMark('zoom-cvi', 'end');
    }

    const txs = await waitVisible(page, '#txs', 8000);
    if (txs) {
      await scrollToLocator(page, txs, 180, 2200);
      segMark('cap-txs', 'point');
      await naturalHover(page, txs.locator('h2').first(), 1800);
      const txLink = txs.locator('a[href*="/tx/"]').first();
      if (await txLink.count() > 0) await naturalHover(page, txLink, 3400);
      else await sleep(2800);
    }
  });
  segMark('03-proof', 'end');

  // ---------------------------------------------------------------
  // 4. Register — 317 tokens graded, then search down to the CVA token we just minted
  // ---------------------------------------------------------------
  segMark('04-register', 'start');
  await seg('04-register', async () => {
    await gotoPage(page, `${BASE}/register/`, { settle: 1400 });
    const kpis = await waitVisible(page, '.kpis', 6000);
    segMark('cap-register-1', 'point');
    if (kpis) await naturalHover(page, kpis, 2600);
    const table = await waitVisible(page, 'table', 6000);
    if (table) { await scrollToLocator(page, table, 240, 1400); await sleep(800); }
    const search = page.locator('.search').first();
    if (await search.count() > 0) {
      segMark('cap-register-2', 'point');
      await naturalType(page, search, 'PVRWB');
      await sleep(600);
      const row = await waitVisible(page, 'table tbody tr:visible', 4000);
      if (row) {
        segMark('zoom-register-row', 'point');
        await naturalHover(page, row, 1200);
        await boxMark('zoom-register-row', row);
        await sleep(2200);
        segMark('zoom-register-row', 'end');
      }
    }
  });
  segMark('04-register', 'end');

  // ---------------------------------------------------------------
  // 5. Outro — back to the ledger, hold
  // ---------------------------------------------------------------
  segMark('05-outro', 'start');
  await seg('05-outro', async () => {
    await gotoPage(page, BASE, { settle: 1400 });
    segMark('cap-outro', 'point');
    await naturalMove(page, 800, 300, { maxMs: 1200 });
    await sleep(2600);
  });
  segMark('05-outro', 'end');

  await ctx.close();
  const webm = await page.video().path();
  await browser.close();

  fs.writeFileSync(`${OUTDIR}/results.json`, JSON.stringify({ results, segLog, webm }, null, 2));
  console.log('\nWEBM:', webm);
  console.log('\nSegment log:');
  for (const s of segLog) console.log(`  ${s.t.toFixed(1)}s  ${s.phase.padEnd(5)} ${s.id}`);
})();
