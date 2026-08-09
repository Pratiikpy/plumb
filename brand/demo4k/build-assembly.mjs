// Computes exact cut points, zoom-punch crops, and caption timings from the real
// recording's results.json, then emits a bash script of ffmpeg commands (no in-script
// exec — Windows cmd.exe quoting breaks complex -vf strings; run the emitted script
// from Git Bash instead).
import fs from 'fs';
import path from 'path';

const DIR = 'C:/Users/prate/cleanverse/brand/demo4k';
const OUT = `${DIR}/output`;
const data = JSON.parse(fs.readFileSync(`${OUT}/results.json`, 'utf-8'));
const webm = data.webm;
const segLog = data.segLog;
const byId = (id, phase) => segLog.find(s => s.id === id && s.phase === phase);
const t = (id, phase) => byId(id, phase).t;
const boxOf = (id) => byId(id, 'box').box;

// ---- Zoom-punch windows: [start, end, box, fillRatio, maxZoom] ----------------
// Narrow the two full-row boxes to their meaningful left portion (token+grade,
// not the trailing address/amount columns) — a punch-in on an already-990px-wide
// row doesn't read as a zoom. cva/cvi boxes are already the right shape as-is.
const refusedBox = boxOf('zoom-refused-row');
const registerBox = boxOf('zoom-register-row');
const ZOOMS = [
  { id: 'refused-row', start: t('zoom-refused-row', 'point'), end: t('zoom-refused-row', 'end'),
    box: { x: refusedBox.x, y: refusedBox.y, width: refusedBox.width * 0.40, height: refusedBox.height } },
  { id: 'cva', start: t('zoom-cva', 'point'), end: t('zoom-cva', 'end'), box: boxOf('zoom-cva') },
  { id: 'cvi', start: t('zoom-cvi', 'point'), end: t('zoom-cvi', 'end'), box: boxOf('zoom-cvi') },
  { id: 'register-row', start: t('zoom-register-row', 'point'), end: t('zoom-register-row', 'end'),
    box: { x: registerBox.x, y: registerBox.y, width: registerBox.width * 0.42, height: registerBox.height } },
].sort((a, b) => a.start - b.start);

// The raw recording's first ~0.7s is a blank about:blank page — recordVideo starts
// capturing at context creation, before the first page.goto() resolves. Measured via
// frame-size sampling of source-30fps.mp4 (real content starts between 0.70-0.73s).
// Trim it from the front of piece-00 and shift every downstream timestamp back by the
// same amount, since everything after piece-00 slides earlier once it's shorter.
const LEAD_TRIM = 0.80;

const FRAME_W = 1600, FRAME_H = 900;
function zoomLevel(box, fillRatio = 0.5, maxZ = 2.2, minZ = 1.15) {
  const z = Math.min((fillRatio * FRAME_W) / box.width, (fillRatio * FRAME_H) / box.height);
  return Math.max(minZ, Math.min(maxZ, z));
}

// ---- Captions: hand-timed against the real segLog, explanatory prose, plain English.
const CAPTIONS = [
  { s: 2.6, e: 6.1, text: 'Every compliance system on-chain can prove what it allowed.' },
  { s: 6.3, e: 8.5, text: 'None could prove what it refused. Until this.' },
  { s: 8.8, e: 13.2, text: 'That refusal record is the audit trail a regulator actually asks for.' },
  { s: 13.5, e: 18.9, text: 'A live ledger — reading real decisions straight off Monad testnet.' },
  { s: 19.3, e: 23.3, text: 'This refusal still succeeded on-chain — so the record survives.' },
  { s: 38.5, e: 41.5, text: 'Open source. MIT-licensed. 637 checks passing.' },
  { s: 43.3, e: 47.3, text: "Here's what a refusal actually looks like." },
  { s: 47.6, e: 50.6, text: 'A transfer to an unverified wallet — refused.' },
  { s: 50.7, e: 53.9, text: 'The transaction still succeeds — so the refusal becomes permanent history.' },
  { s: 54.0, e: 57.4, text: "Cleanverse's CVA lets a business issue a real, compliant token." },
  { s: 57.6, e: 61.6, text: "Plumb didn't just call the API — it issued one for real, and minted it." },
  { s: 64.2, e: 67.5, text: "Cleanverse's CVI is the identity check behind every transfer." },
  { s: 67.7, e: 71.5, text: 'The same registry that made the CVA token possible.' },
  { s: 74.6, e: 81.0, text: 'Every number here links to a real transaction — nothing on this page is a mockup.' },
  { s: 83.5, e: 89.8, text: 'Plumb graded all 317 permissioned tokens Cleanverse lists — the same way.' },
  { s: 93.1, e: 97.0, text: 'Including PVRWB, the token it just minted. Same ruler, no exceptions.' },
  { s: 99.0, e: 102.0, text: 'plumb. — proof over promises.' },
];

const TITLE_DUR = 4.0;
const CLOSE_DUR = 4.5;
const totalMainRaw = segLog[segLog.length - 1].t; // '05-outro' end, source-recording time
const totalMain = totalMainRaw - LEAD_TRIM; // assembled-timeline duration after trimming the blank lead-in
const FINAL_DUR = TITLE_DUR + totalMain + CLOSE_DUR;

console.log('Zoom windows:');
for (const z of ZOOMS) console.log(`  ${z.id}: ${z.start.toFixed(2)}-${z.end.toFixed(2)}s  box=${JSON.stringify(z.box)}  zoom=${zoomLevel(z.box).toFixed(2)}x`);
console.log(`\nMain timeline: ${totalMain.toFixed(2)}s. Title ${TITLE_DUR}s + Close ${CLOSE_DUR}s -> final ${FINAL_DUR.toFixed(2)}s`);
console.log(`Captions: ${CAPTIONS.length} lines`);

// ---- Build the 9-piece cut list for the main 1600x900 timeline ----------------
// (bounds are in SOURCE-recording time — unaffected by LEAD_TRIM except piece 0's start)
const bounds = [LEAD_TRIM, ...ZOOMS.flatMap(z => [z.start, z.end]), totalMainRaw];
const pieces = [];
for (let i = 0; i < bounds.length - 1; i++) {
  const s = bounds[i], e = bounds[i + 1];
  if (e - s < 0.02) continue; // skip degenerate zero-length pieces
  const isZoom = ZOOMS.some(z => Math.abs(z.start - s) < 0.02 && Math.abs(z.end - e) < 0.02);
  pieces.push({ s, e, zoom: isZoom ? ZOOMS.find(z => Math.abs(z.start - s) < 0.02) : null });
}

const WORK = `${OUT}/work`;
fs.mkdirSync(WORK, { recursive: true });

const lines = [];
lines.push('#!/usr/bin/env bash');
lines.push('set -e');
lines.push(`WEBM_RAW="${webm.replace(/\\/g, '/')}"`);
lines.push(`WORK="${WORK}"`);
lines.push(`OUT="${OUT}"`);
lines.push(`DIR="${DIR}"`);
lines.push(`WEBM="$WORK/source-30fps.mp4"`);
lines.push('');
lines.push('echo "=== normalizing source to 30fps (raw webm is native 25fps — zoompan fps=30 on a 25fps');
lines.push('     source silently shortens duration by declaring the wrong frame count/rate) ==="');
lines.push('ffmpeg -y -i "$WEBM_RAW" -r 30 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p "$WEBM"');
lines.push('');
lines.push('echo "=== cutting/zooming pieces ==="');

const concatList = [];
pieces.forEach((p, i) => {
  const dur = (p.e - p.s).toFixed(3);
  const name = `piece-${String(i).padStart(2, '0')}.mp4`;
  concatList.push(name);
  if (p.zoom) {
    const z = p.zoom;
    const Z = zoomLevel(z.box);
    const cx = z.box.x + z.box.width / 2;
    const cy = z.box.y + z.box.height / 2;
    // zoompan with d=1: one output frame per input frame, animating the crop window.
    // Ramp in over the first 0.5s, hold, ramp out over the last 0.5s. 'on' = output frame #.
    const fps = 30;
    const nFrames = Math.max(2, Math.round(parseFloat(dur) * fps));
    const rampFrames = Math.min(15, Math.floor(nFrames / 3));
    const zExpr = `if(lte(on\\,${rampFrames})\\,1+(${Z}-1)*on/${rampFrames}\\,if(gte(on\\,${nFrames - rampFrames})\\,1+(${Z}-1)*(${nFrames}-on)/${rampFrames}\\,${Z}))`;
    const xExpr = `${cx}-(iw/zoom/2)`;
    const yExpr = `${cy}-(ih/zoom/2)`;
    lines.push(
      `ffmpeg -y -ss ${p.s.toFixed(3)} -t ${dur} -i "$WEBM" -filter:v ` +
      `"zoompan=z='${zExpr}':x='${xExpr}':y='${yExpr}':d=1:s=${FRAME_W}x${FRAME_H}:fps=${fps}" ` +
      `-c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/${name}"`
    );
  } else {
    lines.push(
      `ffmpeg -y -ss ${p.s.toFixed(3)} -t ${dur} -i "$WEBM" -r 30 ` +
      `-c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/${name}"`
    );
  }
});

lines.push('');
lines.push('echo "=== concat main pieces ==="');
const listFile = `${WORK}/concat-main.txt`;
fs.writeFileSync(listFile, concatList.map(n => `file '${n}'`).join('\n') + '\n');
lines.push(`ffmpeg -y -f concat -safe 0 -i "$WORK/concat-main.txt" -c copy "$WORK/main-assembled.mp4"`);

fs.writeFileSync(`${WORK}/plan.json`, JSON.stringify({ ZOOMS, CAPTIONS, TITLE_DUR, CLOSE_DUR, totalMain, FINAL_DUR, pieces }, null, 2));
fs.writeFileSync(`${DIR}/assemble-01-cuts.sh`, lines.join('\n') + '\n');
console.log('\nWrote', `${DIR}/assemble-01-cuts.sh`, 'and', `${WORK}/plan.json`);

// ---- Stage 3: burn in captions on the assembled main timeline -----------------
const capDir = `${WORK}/captions`;
fs.mkdirSync(capDir, { recursive: true });
const drawParts = [];
CAPTIONS.forEach((c, i) => {
  const fname = `cap${String(i).padStart(2, '0')}.txt`;
  fs.writeFileSync(`${capDir}/${fname}`, c.text, 'utf-8');
  const fontfile = '../../fonts/Outfit-600.ttf';
  const textfile = `captions/${fname}`;
  drawParts.push(
    `drawtext=fontfile='${fontfile}':textfile='${textfile}':reload=0:` +
    `fontcolor=0x0A0A0A:fontsize=30:line_spacing=6:` +
    `box=1:boxcolor=0xFAFAF7@0.90:boxborderw=18:` +
    `x=(w-text_w)/2:y=h-150:` +
    `enable='between(t\\,${(c.s - LEAD_TRIM).toFixed(2)}\\,${(c.e - LEAD_TRIM).toFixed(2)})'`
  );
});
const capFilterScript = `${WORK}/captions.filter`;
fs.writeFileSync(capFilterScript, `[0:v]${drawParts.join(',\n')}[out]`);

const stage3 = [
  '#!/usr/bin/env bash', 'set -e',
  `cd "${WORK}"`,
  'echo "=== burning in captions ==="',
  `ffmpeg -y -i main-assembled.mp4 -filter_complex_script captions.filter -map "[out]" -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p main-captioned.mp4`,
  'ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 main-captioned.mp4',
].join('\n') + '\n';
fs.writeFileSync(`${DIR}/assemble-02-captions.sh`, stage3);
console.log('Wrote', `${DIR}/assemble-02-captions.sh`);

// ---- Stage 4: concat title + captioned-main + closing, generate/mux music, 4K upscale
const stage4 = [
  '#!/usr/bin/env bash', 'set -e',
  `cd "${WORK}"`,
  'echo "=== concat title + main + closing ==="',
  `printf "file 'card-title.mp4'\\nfile 'main-captioned.mp4'\\nfile 'card-closing.mp4'\\n" > concat-final.txt`,
  'ffmpeg -y -f concat -safe 0 -i concat-final.txt -c copy assembled-silent.mp4',
  'ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 assembled-silent.mp4',
].join('\n') + '\n';
fs.writeFileSync(`${DIR}/assemble-03-concat.sh`, stage4);
console.log('Wrote', `${DIR}/assemble-03-concat.sh`);
