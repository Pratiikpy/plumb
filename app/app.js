/* gatecheck — reads scan results and queries live Monad.
   No framework, no build step, no dependencies. Runs from a file:// URL or any
   static host, which matters because the whole project runs on zero budget. */

'use strict';

const RPC = 'https://testnet-rpc.monad.xyz';
const APASS = '0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9';
const SEL_GET_APASS = '0x6a069f61'; // getAPassData(address)
const SEL_OWNER_OF  = '0x6352211e'; // ownerOf(uint256)

const VERDICT_CLASS = {
  ENFORCING: 'enforcing',
  DECORATIVE: 'decorative',
  GATE_NOT_OBSERVABLE: 'unobservable',
  NO_SUPPLY: 'nosupply',
  UNREACHABLE: 'nosupply'
};
const VERDICT_LABEL = {
  ENFORCING: 'Enforcing',
  DECORATIVE: 'Decorative',
  GATE_NOT_OBSERVABLE: 'Not observable',
  NO_SUPPLY: 'Zero supply',
  UNREACHABLE: 'Unreachable'
};

const $ = (s) => document.querySelector(s);
const el = (t, c, txt) => {
  const n = document.createElement(t);
  if (c) n.className = c;
  if (txt !== undefined) n.textContent = txt;   // textContent, never innerHTML
  return n;
};

/* ------------------------------------------------------------------ rpc */

async function rpc(method, params) {
  const r = await fetch(RPC, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method, params })
  });
  return r.json();
}

const pad = (hex) => hex.toLowerCase().replace(/^0x/, '').padStart(64, '0');

async function ethCall(to, data) {
  return rpc('eth_call', [{ to, data }, 'latest']);
}

/* ------------------------------------------------------------------ scan table */

let ROWS = [];
let FILTER = 'all';

async function loadScans() {
  const files = ['data/scan-monad.json', 'data/scan-base.json'];
  const out = [];
  for (const f of files) {
    try {
      const r = await fetch(f);
      if (!r.ok) continue;
      const d = await r.json();
      for (const x of d.results) out.push(x);
    } catch (_) { /* a missing scan file is not fatal — show what we have */ }
  }
  return out;
}

function refusalOf(row) {
  for (const k of Object.keys(row.vectors || {})) {
    const v = row.vectors[k];
    if (v && v.refusal) {
      const full = v.refusal.split('  [')[0];
      // Short label for the cell; the full sentence goes in the tooltip. A table
      // column is not the place for a paragraph.
      const m = full.match(/^([A-Za-z]+)\(/);
      const short = m ? m[1] : (v.selector || full).slice(0, 18);
      return { short, full, unknown: full.startsWith('UNKNOWN') };
    }
  }
  return null;
}

/* Raw base units are unreadable. Render with the token's own decimals, and fall
   back to a compact form when decimals are unknown rather than printing 26 digits. */
function fmtSupply(raw, decimals) {
  if (raw === undefined || raw === null) return '—';
  const v = BigInt(raw);
  if (v === 0n) return '0';
  if (decimals === null || decimals === undefined) {
    const s = v.toString();
    return s.length > 12 ? `${s[0]}.${s.slice(1, 3)}e${s.length - 1}` : Number(v).toLocaleString('en-US');
  }
  const d = BigInt(decimals);
  const base = 10n ** d;
  const whole = v / base;
  const frac = v % base;
  if (whole === 0n) {
    const f = frac.toString().padStart(Number(d), '0').replace(/0+$/, '').slice(0, 4);
    return '0.' + (f || '0');
  }
  if (whole > 10n ** 15n) {
    const s = whole.toString();
    return `${s[0]}.${s.slice(1, 3)}e${s.length - 1}`;
  }
  const w = Number(whole).toLocaleString('en-US');
  if (whole < 1000n) {
    const f = frac.toString().padStart(Number(d), '0').slice(0, 2).replace(/0+$/, '');
    return f ? `${w}.${f}` : w;
  }
  return w;
}

function renderStats() {
  const n = ROWS.length;
  const by = (v) => ROWS.filter((r) => r.verdict === v).length;
  $('#s-total').textContent = n || '—';
  $('#s-dead').textContent = n ? `${Math.round((by('NO_SUPPLY') / n) * 100)}%` : '—';
  $('#s-enf').textContent = by('ENFORCING') || '0';
  $('#s-unobs').textContent = by('GATE_NOT_OBSERVABLE') || '0';
}

function renderTable() {
  const tb = $('#tbody');
  tb.textContent = '';
  const rows = ROWS
    .filter((r) => FILTER === 'all' || r.verdict === FILTER)
    .sort((a, b) => (b.total_supply || 0) - (a.total_supply || 0));

  if (!rows.length) {
    const tr = el('tr');
    const td = el('td', 'muted', 'No tokens match this filter.');
    td.colSpan = 5;
    tr.appendChild(td);
    tb.appendChild(tr);
  }

  for (const r of rows) {
    const tr = el('tr');
    tr.appendChild(el('td', 'mono', r.symbol || '—'));
    tr.appendChild(el('td', 'mono', r.chain || '—'));

    const sup = el('td', 'num');
    sup.textContent = fmtSupply(r.total_supply, r.decimals);
    if (r.total_supply !== undefined) sup.title = `${r.total_supply} base units`;
    tr.appendChild(sup);

    const vtd = el('td');
    const pill = el('span', 'pill ' + (VERDICT_CLASS[r.verdict] || ''), VERDICT_LABEL[r.verdict] || r.verdict);
    vtd.appendChild(pill);
    tr.appendChild(vtd);

    const ref = refusalOf(r);
    const rtd = el('td', 'mono');
    if (ref) {
      const tag = el('span', ref.unknown ? 'muted' : 'refusal', ref.short);
      tag.title = ref.full;
      rtd.appendChild(tag);
    } else {
      rtd.className = 'mono muted';
      rtd.textContent = '—';
    }
    tr.appendChild(rtd);
    tb.appendChild(tr);
  }

  $('#tblnote').textContent =
    `Showing ${rows.length} of ${ROWS.length}. "Not observable" means no credentialed holder ` +
    `could be established — it is not a claim that the gate is broken.`;
}

/* ------------------------------------------------------------------ lexicon */

const LEXICON = [
  ['0xa6725971', 'NoAPass(address)', 'The named address holds no A-Pass credential.',
   'Absent from the 4byte registry. Recovered by selector brute-force. Carries the failing address in its payload.'],
  ['0xc8fb0862', 'TokenNotTransferable()', 'Soulbound — transfer and approve are disabled.',
   'Confirmed via the 4byte registry.'],
  ['0x308b32a5', 'CountryBlacklisted(address)', 'Blocked by a jurisdiction rule.',
   'Proves country gating IS enforced on-chain, which the rule struct alone does not show.'],
  ['0x8a4e1859', 'ComplianceFailed(address)', 'Failed the token rule set — tier or group.',
   'The rule-engine refusal.'],
  ['0x649815a5', 'TokenIsPaused()', 'Globally paused. No transfer can proceed.',
   'Carries no argument — a global switch, not a per-address decision.']
];

function renderLexicon() {
  const wrap = $('#lex');
  for (const [sel, sig, meaning, note] of LEXICON) {
    const c = el('div', 'card');
    c.appendChild(el('div', 'kicker', sel));
    c.appendChild(el('h3', 'mono', sig));
    c.appendChild(el('p', null, meaning));
    const n = el('p', 'muted', note);
    n.style.marginTop = '.5rem';
    n.style.fontSize = '.85rem';
    c.appendChild(n);
    wrap.appendChild(c);
  }
  $('#lexpending').textContent =
    'Two selectors resisted ~2,000 candidate signatures and are recorded as unknown rather ' +
    'than guessed: 0x9742a8f1 (blocks credentialed holders on four tokens) and 0x51d86cca.';
}

/* ------------------------------------------------------------------ checker */

function decodeAPass(hex) {
  const w = [];
  const raw = hex.replace(/^0x/, '');
  for (let i = 0; i < raw.length; i += 64) w.push(raw.slice(i, i + 64));
  if (w.length < 9) return null;
  const num = (i) => BigInt('0x' + w[i]);
  const ascii = (i) => {
    const b = w[i].replace(/(00)+$/, '');
    let s = '';
    for (let j = 0; j < b.length; j += 2) {
      const code = parseInt(b.slice(j, j + 2), 16);
      if (code >= 32 && code < 127) s += String.fromCharCode(code);
    }
    return s;
  };
  return {
    status: num(0),
    tier: num(1),
    subTier: num(2),
    group: ascii(3),
    subGroup: ascii(4),
    expiry: num(5),
    kycHash: '0x' + w[8]
  };
}

async function check() {
  const addr = $('#addr').value.trim();
  const box = $('#result');
  box.textContent = '';

  if (!/^0x[0-9a-fA-F]{40}$/.test(addr)) {
    box.appendChild(el('div', 'note risk', 'That is not a 20-byte address.'));
    return;
  }

  $('#go').disabled = true;
  box.appendChild(el('p', 'muted', 'Reading the chain…'));

  try {
    // Existence first: tokenId is uint160(address), so no registry lookup is needed.
    const idHex = pad(addr);
    const owner = await ethCall(APASS, SEL_OWNER_OF + idHex);
    const exists = !!owner.result && owner.result !== '0x';

    box.textContent = '';

    if (!exists) {
      const line = el('div', 'verdict-line');
      line.appendChild(el('span', 'pill decorative', 'No credential'));
      line.appendChild(el('strong', null, 'This address holds no A-Pass.'));
      box.appendChild(line);
      box.appendChild(el('div', 'note', 'Every A-Token transfer to or from it reverts with NoAPass(address).'));
      return;
    }

    const res = await ethCall(APASS, SEL_GET_APASS + idHex);
    const d = res.result ? decodeAPass(res.result) : null;
    if (!d) {
      box.appendChild(el('div', 'note risk', 'The credential exists but could not be decoded.'));
      return;
    }

    const active = d.status === 1n;
    const noKyc = /^0x0+$/.test(d.kycHash);
    const noExpiry = d.expiry === 0n;
    const expired = !noExpiry && d.expiry * 1000n < BigInt(Date.now());

    const line = el('div', 'verdict-line');
    const okAll = active && !noKyc && !expired;
    line.appendChild(el('span', 'pill ' + (okAll ? 'enforcing' : 'decorative'),
                        okAll ? 'Verified' : 'Credential exists'));
    line.appendChild(el('strong', null, okAll
      ? 'Active, with KYC behind it.'
      : 'Present — but it does not mean what it looks like.'));
    box.appendChild(line);

    const dl = el('dl', 'kv');
    const add = (k, v) => { dl.appendChild(el('dt', null, k)); dl.appendChild(el('dd', null, v)); };
    add('Status', active ? '1 — active' : String(d.status) + ' — not active');
    add('Tier', `${d.tier} · sub ${d.subTier}`);
    add('Group', (d.group || '—') + (d.subGroup ? ' / ' + d.subGroup : ''));
    add('Expiry', noExpiry ? '0 — none set' : new Date(Number(d.expiry) * 1000).toISOString().slice(0, 10));
    add('KYC hash', noKyc ? '0x000… — nothing behind it' : d.kycHash);
    box.appendChild(dl);

    if (noKyc) {
      box.appendChild(el('div', 'note risk',
        'This credential has a zero KYC hash. Cleanverse’s own gate admits it, because ' +
        'that gate checks whether a credential exists — not whether anyone was verified. ' +
        'Our CompliantAsset refuses it.'));
    }
    if (noExpiry) {
      box.appendChild(el('div', 'note', 'No expiry was ever set on this credential.'));
    }
    if (expired) {
      box.appendChild(el('div', 'note risk', 'This credential has expired.'));
    }
    if (okAll) {
      box.appendChild(el('div', 'note proof', 'Substance checks pass: active, unexpired, with a real KYC hash.'));
    }
  } catch (e) {
    box.textContent = '';
    box.appendChild(el('div', 'note risk', 'Could not reach the Monad RPC. Nothing was sent.'));
  } finally {
    $('#go').disabled = false;
  }
}

/* ------------------------------------------------------------------ boot */

document.addEventListener('DOMContentLoaded', async () => {
  renderLexicon();

  const nav = $('#nav');
  addEventListener('scroll', () => nav.classList.toggle('scrolled', scrollY > 8), { passive: true });

  $('#go').addEventListener('click', check);
  $('#addr').addEventListener('keydown', (e) => { if (e.key === 'Enter') check(); });
  $('#try').addEventListener('click', () => {
    $('#addr').value = '0x888895E314BF33CEeBCF5320279061aed3a5E2bd';
    check();
  });

  document.querySelectorAll('.chip').forEach((c) => {
    c.addEventListener('click', () => {
      document.querySelectorAll('.chip').forEach((o) => o.setAttribute('aria-pressed', 'false'));
      c.setAttribute('aria-pressed', 'true');
      FILTER = c.dataset.filter;
      renderTable();
    });
  });

  ROWS = await loadScans();
  if (!ROWS.length) {
    $('#tbody').textContent = '';
    const tr = el('tr');
    const td = el('td', 'muted',
      'Scan results not found. Run: python scan.py --chain monad --rpc http://127.0.0.1:8546 --fabricate');
    td.colSpan = 5;
    tr.appendChild(td);
    $('#tbody').appendChild(tr);
    return;
  }
  renderStats();
  renderTable();
});
