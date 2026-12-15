# REG_71 — Tone1 frequency word

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-71.md) · [Differences](../differences.md)

**Reset:** `0x8517`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`TONE1_FREQ`](#field-bk4819-71-0-0) | `rw` / `rw` | `0b1000010100010111`<br>`0x8517` | Tone1 frequency word = f × 10.32444. |

<a id="field-bk4819-71-0-0"></a>
**Bits 15:0 · `TONE1_FREQ` — Tone1 frequency word**

Word = f × 10.32444 (26 MHz crystal): 0.0969 Hz per LSB, up to about 6.3 kHz. Also the scrambler frequency.

---

[Previous: REG_70](reg-70.md) · [Next: REG_72](reg-72.md)
