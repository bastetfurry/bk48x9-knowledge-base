# REG_29 — TX compressor

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-29.md) · [Differences](../differences.md)

**Reset:** `0xA600`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`COMP_RATIO`](#field-bk4829-29-1-0) | `rw` / `rw` | `0b10`<br>`0x2` | Compressor ratio; 00 off, slopes 0.77/0.54/0.30 dB/dB. |
| `13:7`<br>`0x3F80` | [`COMP_0DB`](#field-bk4829-29-1-1) | `rw` / `rw` | `0b1001100`<br>`0x4C` | Compressor 0 dB point, 1 dB per code. |
| `6:0`<br>`0x007F` | [`COMP_NOISE`](#field-bk4829-29-1-2) | `rw` / `rw` | `0b0000000`<br>`0x00` | Compressor noise point; no compression gain below it. |

<a id="field-bk4829-29-1-0"></a>
**Bits 15:14 · `COMP_RATIO` — Compressor ratio**

Not measured (needs a mic-path test); assumed as on the BK4819.

<a id="field-bk4829-29-1-1"></a>
**Bits 13:7 · `COMP_0DB` — Compressor 0 dB point**

Not measured (needs a mic-path test); assumed as on the BK4819.

<a id="field-bk4829-29-1-2"></a>
**Bits 6:0 · `COMP_NOISE` — Compressor noise point**

Not measured (needs a mic-path test); assumed as on the BK4819.

---

[Previous: REG_28](reg-28.md) · [Next: REG_2A](reg-2A.md)
