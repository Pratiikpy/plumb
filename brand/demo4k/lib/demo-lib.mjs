// Demo-video recording library: natural cursor + smooth motion + ffmpeg capture.
// Used by record-demo.mjs. Capture = full 2560x1440 desktop via gdigrab (Rabby
// popup windows land in frame), in-page rendered cursor (Playwright's virtual
// mouse never moves the OS cursor, so we draw one that tracks real mousemove
// events and ripples on mousedown). Final assembly downscales to 1920x1080.
import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';

export const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
export const OUT = 'C:/Users/prate/Downloads/arb builder/qa-evidence/demo-video';
export const CLIPS = path.join(OUT, 'clips');
fs.mkdirSync(CLIPS, { recursive: true });

/* ── In-page cursor overlay ─────────────────────────────────────── */
export const CURSOR_INIT = `(() => {
  if (window.__demoCursorInstalled) return; window.__demoCursorInstalled = true;
  const install = () => {
    if (!document.body) return requestAnimationFrame(install);
    if (document.getElementById('__demo_cursor')) return;
    const st = document.createElement('style');
    st.textContent = '@keyframes __demoRipple{from{opacity:.8;transform:translate(-50%,-50%) scale(1)}to{opacity:0;transform:translate(-50%,-50%) scale(3.4)}}';
    document.head.appendChild(st);
    const c = document.createElement('div');
    c.id = '__demo_cursor';
    c.style.cssText = 'position:fixed;left:-40px;top:-40px;width:26px;height:26px;z-index:2147483647;pointer-events:none;opacity:0;filter:drop-shadow(0 1px 2px rgba(0,0,0,.35))';
    c.innerHTML = '<svg width="26" height="26" viewBox="0 0 24 24"><path d="M5 2 L5 19.5 L9.6 15.6 L12.4 21.8 L15.2 20.4 L12.4 14.4 L18.5 14 Z" fill="#ffffff" stroke="#1a1714" stroke-width="1.3" stroke-linejoin="round"/></svg>';
    document.body.appendChild(c);
    window.addEventListener('mousemove', (e) => { c.style.opacity = '1'; c.style.left = e.clientX + 'px'; c.style.top = e.clientY + 'px'; }, { passive: true, capture: true });
    window.addEventListener('mousedown', (e) => {
      const r = document.createElement('div');
      r.style.cssText = 'position:fixed;left:' + e.clientX + 'px;top:' + e.clientY + 'px;width:10px;height:10px;border-radius:999px;border:2px solid rgba(26,23,20,.65);z-index:2147483646;pointer-events:none;transform:translate(-50%,-50%);animation:__demoRipple .5s ease-out forwards';
      document.body.appendChild(r); setTimeout(() => r.remove(), 600);
    }, { capture: true });
  };
  install();
  document.addEventListener('DOMContentLoaded', install);
})();`;

/* ── Natural mouse motion (easeInOutCubic, distance-scaled duration) ── */
const pos = { x: 200, y: 200 };
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export async function naturalMove(page, tx, ty, { minMs = 380, maxMs = 950 } = {}) {
  const dx = tx - pos.x, dy = ty - pos.y;
  const dist = Math.hypot(dx, dy);
  if (dist < 2) return;
  const dur = Math.max(minMs, Math.min(maxMs, dist * 0.85));
  const steps = Math.max(12, Math.round(dur / 16));
  // gentle arc: perpendicular bow up to 4% of distance, feels human not robotic
  const bow = Math.min(28, dist * 0.04) * (Math.random() > 0.5 ? 1 : -1);
  const px = -dy / (dist || 1), py = dx / (dist || 1);
  for (let i = 1; i <= steps; i++) {
    const t = ease(i / steps);
    const arc = Math.sin(t * Math.PI) * bow;
    await page.mouse.move(pos.x + dx * t + px * arc, pos.y + dy * t + py * arc);
    await sleep(dur / steps);
  }
  pos.x = tx; pos.y = ty;
}
export async function naturalClick(page, target, { settleMs = 260, button = 'left' } = {}) {
  let x, y;
  if (Array.isArray(target)) [x, y] = target;
  else {
    const box = await target.boundingBox();
    if (!box) throw new Error('naturalClick: target not visible');
    x = box.x + box.width / 2 + (Math.random() * 8 - 4);
    y = box.y + box.height / 2 + (Math.random() * 4 - 2);
  }
  await naturalMove(page, x, y);
  await sleep(settleMs);
  await page.mouse.down({ button }); await sleep(90); await page.mouse.up({ button });
}
export async function naturalHover(page, target, holdMs = 2000) {
  const box = await target.boundingBox();
  if (!box) return;
  await naturalMove(page, box.x + box.width / 2, box.y + box.height / 2);
  await sleep(holdMs);
}
/** Type like a person: focus first (naturalClick), then keystrokes 80-150ms apart. */
export async function naturalType(page, locator, text) {
  await naturalClick(page, locator);
  await sleep(350);
  for (const ch of text) { await page.keyboard.type(ch); await sleep(80 + Math.random() * 70); }
}
/** Smooth in-page scroll with eased stepping, driven from the NODE side.
 *  (A previous rAF-in-page version hung FOREVER when the window lost focus:
 *  background tabs pause requestAnimationFrame, so the promise never settled
 *  and a run stalled 4 hours. Node-side stepping is throttle-proof.) */
export async function smoothScroll(page, deltaY, durMs = 2800) {
  const from = await page.evaluate(() => window.scrollY);
  const steps = Math.max(10, Math.round(durMs / 33));
  for (let i = 1; i <= steps; i++) {
    const t = ease(i / steps);
    await page.evaluate((y) => window.scrollTo(0, y), from + deltaY * t).catch(() => {});
    await sleep(durMs / steps);
  }
}
/** Park the virtual cursor somewhere neutral (off the content). */
export async function parkCursor(page) { await naturalMove(page, 2380, 1180, { maxMs: 600 }); }

/* ── ffmpeg desktop capture ─────────────────────────────────────── */
export function startCapture(outFile) {
  const args = ['-y', '-f', 'gdigrab', '-framerate', '30', '-draw_mouse', '0',
    '-video_size', '2560x1440', '-offset_x', '0', '-offset_y', '0', '-i', 'desktop',
    '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '18', '-pix_fmt', 'yuv420p', outFile];
  const proc = spawn('ffmpeg', args, { stdio: ['pipe', 'ignore', 'pipe'] });
  let err = ''; proc.stderr.on('data', (d) => { err += d; });
  proc.errLog = () => err.slice(-400);
  return proc;
}
export async function stopCapture(proc) {
  try { proc.stdin.write('q'); } catch { /* already dead */ }
  await new Promise((r) => { proc.on('exit', r); setTimeout(() => { proc.kill('SIGKILL'); r(); }, 8000); });
}

/* ── Foreground guard: the demo window MUST be frontmost for gdigrab ── */
export async function activateDemoWindow(clickX = -1, clickY = -1) {
  const r = await new Promise((res) => {
    const p = spawn('powershell', ['-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
      'C:/Users/prate/Downloads/arb builder/scripts/demo-video/activate-window.ps1',
      '-ClickX', String(clickX), '-ClickY', String(clickY)], { stdio: ['ignore', 'pipe', 'ignore'] });
    let out = ''; p.stdout.on('data', (d) => { out += d; });
    p.on('exit', () => res(out.trim()));
    setTimeout(() => { p.kill(); res('TIMEOUT'); }, 12000);
  });
  console.log(`   · window activate: ${r}`);
  if (r === 'NOWINDOW') throw new Error('demo browser window not found');
  return r;
}

/* ── Scene wrapper: lead-in/tail padding + duration log ─────────── */
export async function recordScene(id, fn) {
  const file = path.join(CLIPS, `${id}.mkv`);
  console.log(`\n■ REC ${id} -> ${file}`);
  await activateDemoWindow();
  await sleep(400);
  const cap = startCapture(file);
  await sleep(1100); // capture warm-up + lead-in headroom for the edit
  const t0 = Date.now();
  const events = [];
  const mark = (label) => { events.push({ label, atSec: +((Date.now() - t0) / 1000).toFixed(1) }); console.log(`   · ${((Date.now() - t0) / 1000).toFixed(1)}s ${label}`); };
  try {
    await fn(mark);
  } finally {
    await sleep(900); // tail
    await stopCapture(cap);
  }
  const dur = ((Date.now() - t0) / 1000).toFixed(1);
  fs.writeFileSync(path.join(CLIPS, `${id}.json`), JSON.stringify({ id, durSec: +dur, events }, null, 2));
  console.log(`■ DONE ${id} (${dur}s performed)`);
  return file;
}
