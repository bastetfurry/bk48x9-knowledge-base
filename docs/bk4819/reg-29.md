# REG_29 — TX compressor

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-29.md) · [Differences](../differences.md)

**Reset:** `0xAB40`

**Notes**

COMP_RATIO, COMP_NOISE: [REG_29&lt;15:14&gt;](reg-29.md#field-bk4819-29-0-0) ratio: 00 off, 01 / 10 / 11 slopes 0.77 / 0.54 / 0.30 dB/dB (doc 1.333:1, [REG_29&lt;2:1&gt;](reg-29.md), [REG_29&lt;4:1&gt;](reg-29.md)).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`COMP_RATIO`](#field-bk4819-29-0-0) | `rw` / `rw` | `0b10`<br>`0x2` | Compressor ratio; 00 off, slopes 0.77/0.54/0.30 dB/dB. |
| `13:7`<br>`0x3F80` | [`COMP_0DB`](#field-bk4819-29-0-1) | `rw` / `rw` | `0b1010110`<br>`0x56` | Compressor 0 dB point, 1 dB per code. |
| `6:0`<br>`0x007F` | [`COMP_NOISE`](#field-bk4819-29-0-2) | `rw` / `rw` | `0b1000000`<br>`0x40` | Compressor noise point; no compression gain below it. |

<a id="field-bk4819-29-0-0"></a>
**Bits 15:14 · `COMP_RATIO` — Compressor ratio**

Active only with [REG_31&lt;3&gt;](reg-31.md#field-bk4819-31-0-5) = 1. Conditions: see the layout notes.

<a id="field-bk4819-29-0-1"></a>
**Bits 13:7 · `COMP_0DB` — Compressor 0 dB point**

[REG_29&lt;13:7&gt;](reg-29.md#field-bk4819-29-0-1) = 0 dB point, 1 dB per code.

<a id="field-bk4819-29-0-2"></a>
**Bits 6:0 · `COMP_NOISE` — Compressor noise point**

Active only with [REG_31&lt;3&gt;](reg-31.md#field-bk4819-31-0-5) = 1. [REG_29&lt;13:7&gt;](reg-29.md#field-bk4819-29-0-1) = 0 dB point, 1 dB per code. [REG_29&lt;6:0&gt;](reg-29.md#field-bk4819-29-0-2) = noise point: below it no compression gain. Conditions: see the layout notes.

---

[Previous: REG_28](reg-28.md) · [Next: REG_2A](reg-2A.md)
