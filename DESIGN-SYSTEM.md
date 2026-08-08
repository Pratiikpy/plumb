# Design system

Adopted from the user's `blank.` brand kit (brand.myblank.app/brand-kit), which is the
reference for how this product should look and sound.

**One line: mostly white, a little ink, a whisper of green — and green means proof.**

---

## Colour

| Token | Hex | Use |
|---|---|---|
| Ink | `#0A0A0A` | type, primary CTAs, marks |
| Stone | `#1D1D1F` | hover states, deep ground |
| **Cipher** | `#059669` | **proof, live, verified — nothing else** |
| **Redline** | `#C2410C` | **risk and errors — nothing else** |
| Paper | `#FFFFFF` | default surface |
| Halo | `#FAFAF7` | warm surface |
| Veil | `#F8FAFC` | cards and fields |
| Line | `#E5E7EB` | borders |
| Fog | `#9CA3AF` | muted UI |
| Graphite | `#6B7280` | secondary text |

**Ratio, enforced: Paper/Veil 60% · Ink 33% · Cipher 7%.** If green is everywhere it stops
meaning verified.

### How this maps to our verdicts

The palette already speaks our language, which is why it fits:

| Verdict | Colour | Why |
|---|---|---|
| `ENFORCING` | **Cipher** | proven, verified — the gate demonstrably fired |
| `DECORATIVE` | **Redline** | risk — a control that does not control |
| `GATE_NOT_OBSERVABLE` | Graphite | we make no claim. Must never look like a verdict |
| `NO_SUPPLY` | Fog | a deployment, not a market |
| Refusal reasons | Redline | `NoAPass`, `CountryBlacklisted`, `ComplianceFailed` |

`GATE_NOT_OBSERVABLE` being grey rather than amber is deliberate. Amber reads as "mild
warning"; grey reads as "no data". The second is the truth.

## Type

- **Outfit** — everything. 300/400/500/600/800.
- **JetBrains Mono** — labels, addresses, tx hashes, selectors, block numbers, proof states.

| Role | Size / line | Weight |
|---|---|---|
| Display | 88 / 84 | 600 |
| H1 | 56 / 58 | 600 |
| H2 | 40 / 44 | 600 |
| H3 | 24 / 29 | 600 |
| Body | 18 / 28 | 400 |
| Kicker | 13 / 20 | 600, mono, uppercase, `0.14em` |
| Mono | 13 / 18 | 400 |

Display letter-spacing `-0.055em`. Tight and confident.

Every address, selector and block number is **mono**. `0xa6725971` must never be set in Outfit.

## Layout

- Section grid: `190px` mono meta column + content, `3.25rem` gap
- Sections numbered: `01 / CONTROL PROBE`, `02 / REFUSAL LEDGER`
- Radii: `8px` / `12px` / `20px`
- Borders `1px solid Line`, sharp
- **No shadows. No gradients. No effects.** Ever.
- Motion is short. Reduced-motion respected.

## Voice

Terse. Declarative. Slightly conspiratorial. A note left on a kitchen counter.

**Write like this**
- "The gate fired. Here is the block it fired at."
- "58% of these tokens have never been issued to anyone."
- "We could not observe this gate. That is not the same as it being broken."
- "No one has ever exited this asset."

**Never write like this**
- "Revolutionizing compliance for everyone."
- "Next-generation RWA infrastructure platform."
- "Trust reimagined for institutions."
- "Join the movement."

## The rule that matters most

The `blank.` motif is redaction — the brand *is* what is hidden.

**Ours is the inverse: the brand is what is shown.** Every number carries its block, its
source, and a one-command way to re-derive it. Where `blank.` redacts, we cite.

Same discipline, opposite direction — and the same reason it works: the visual system is the
argument, not decoration on top of one.
