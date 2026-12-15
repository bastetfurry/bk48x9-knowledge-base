# REG_24 — DTMF / SelCall detector control

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-24.md) · [Differences](../differences.md)

**Reset:** `0x8C5E`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`DTMF_BIT15`](#field-bk4829-24-1-0) | `rw` / `rw` | `0b1`<br>`0x1` | Keep 1; with 0 no DTMF symbol is detected. |
| `14:7`<br>`0x7F80` | [`DTMF_THRESHOLD`](#field-bk4829-24-1-1) | `rw` / `rw` | `0b00011000`<br>`0x18` | DTMF detection threshold 0-255; the firmware uses 130 (baseline). |
| `6`<br>`0x0040` | [`DTMF_BIT6`](#field-bk4829-24-1-2) | `rw` / `rw` | `0b1`<br>`0x1` | Undocumented; firmware sets it; clearing has no effect on DTMF detection. |
| `5`<br>`0x0020` | [`DTMF_ENABLE`](#field-bk4829-24-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables the DTMF detector. |
| `4`<br>`0x0010` | [`DTMF_MODE`](#field-bk4829-24-1-4) | `rw` / `rw` | `0b1`<br>`0x1` | 1 = DTMF, 0 = SelCall. |
| `3:0`<br>`0x000F` | [`MAX_SYMBOL`](#field-bk4829-24-1-5) | `rw` / `rw` | `0b1110`<br>`0xE` | Highest SelCall symbol; use 15 for DTMF. |

<a id="field-bk4829-24-1-0"></a>
**Bits 15 · `DTMF_BIT15` — Undocumented DTMF control**

Keep 1. With 0, no DTMF symbol is detected ([REG_0B](reg-0B.md) never changes), though a few late [REG_02&lt;11&gt;](reg-02.md#field-bk4829-02-1-4) events still occur. What it controls is not known.

<a id="field-bk4829-24-1-1"></a>
**Bits 14:7 · `DTMF_THRESHOLD` — DTMF detection threshold**

With a clean tone pair, every threshold from 0 up to an edge detects and nothing above it; 255 never detects. Edge: 240 (symbol 5) and 248 (#) with both tones at gain 0x30 on a BK4819 sender, 224 and 232 at gains 0x08 and 0x02 (7.6 and 9.0 dB lower). Weak signals not measured.

<a id="field-bk4829-24-1-2"></a>
**Bits 6 · `DTMF_BIT6` — Undocumented DTMF control**

Clearing it has no effect on DTMF detection.

<a id="field-bk4829-24-1-3"></a>
**Bits 5 · `DTMF_ENABLE` — DTMF / SelCall enable**

As on the BK4819: 0 = no DTMF detection (no [REG_02&lt;11&gt;](reg-02.md#field-bk4829-02-1-4) event, [REG_0B](reg-0B.md) unchanged).

<a id="field-bk4829-24-1-4"></a>
**Bits 4 · `DTMF_MODE` — DTMF or SelCall mode**

1 = DTMF. With 0 (SelCall), DTMF tone pairs are not detected.

<a id="field-bk4829-24-1-5"></a>
**Bits 3:0 · `MAX_SYMBOL` — SelCall max symbol**

Matters in DTMF mode. With 9 or 15, every symbol tested (1, 5, 9, D, #) is detected normally. With 0, 1 or 4, detection breaks: 9, D and # give nothing, 5 gives late or repeated events and a wrong code (1 with 0) or nothing (1); 1 still gives an event. Use 15.

---

[Previous: REG_23](reg-23.md) · [Next: REG_25](reg-25.md)
