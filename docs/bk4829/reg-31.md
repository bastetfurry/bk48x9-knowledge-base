# REG_31 — Function enables

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-31.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`NO_EFFECT15_8`](#field-bk4829-31-1-0) | `rw` / `rw` | `0b00000000`<br>`0x00` | No effect of any single bit on TX (±0.1 dB, 3/3). |
| `7`<br>`0x0080` | [`TX_DEAFEN_7`](#field-bk4829-31-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | TX deafen bit 7: no carrier within 100 kHz; RX deafens. |
| `6`<br>`0x0040` | `NO_EFFECT6` | `rw` / `rw` | `0b0`<br>`0x0` | No RX effect at two source levels. No TX effect of 6 or 2. |
| `5`<br>`0x0020` | [`DSP_RESET`](#field-bk4829-31-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | Held: tones silent and DC output; RX DSP reset. |
| `4`<br>`0x0010` | [`TX_DEAFEN_4`](#field-bk4829-31-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | TX deafen bit 4: no carrier within 100 kHz; RX deafens. |
| `3`<br>`0x0008` | [`COMPANDER`](#field-bk4829-31-1-5) | `rw` / `rw` | `0b0`<br>`0x0` | RX: fixed expander about 1:2 (1.8-1.9 dB per dB), unity near 2.3 kHz deviation at 1 kHz; [REG_28](reg-28.md) ratio fields do not change it. |
| `2`<br>`0x0004` | [`VOX_ENABLE`](#field-bk4829-31-1-6) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables VOX detection; [REG_64](reg-64.md) then tracks the mic. |
| `1`<br>`0x0002` | `SCRAMBLER` | `rw` / `rw` | `0b0`<br>`0x0` | 1 = scrambler: FM tones drop by 30-50 dB. |
| `0`<br>`0x0001` | [`AM_DEMOD`](#field-bk4829-31-1-8) | `rw` / `rw` | `0b0`<br>`0x0` | 0 = AM demodulator enable; FM tones drop by more than 40 dB. |

<a id="field-bk4829-31-1-0"></a>
**Bits 15:8 · `NO_EFFECT15_8` — No effect found (TX, single bits)**

No effect of any single bit on TX (±0.1 dB, 3/3); RX not tested on this chip.

<a id="field-bk4829-31-1-1"></a>
**Bits 7 · `TX_DEAFEN_7` — TX deafen**

TX: 7 or 4 leaves no carrier within 100 kHz; 6: no effect; 5, see the next field. RX: each deafens the receiver. TX: each leaves no carrier within 100 kHz of the channel (wider offsets not checked), as on the BK4819.

<a id="field-bk4829-31-1-3"></a>
**Bits 5 · `DSP_RESET` — Tone1 phase / DSP reset**

Undocumented. TX: while held, both tones are silent and the output holds a DC level (gain × sin of the frozen phase); [REG_6F](reg-6F.md) reads 4400. A pulse sets the Tone1 phase to 0: with [REG_71](reg-71.md) = 0 the output then holds gain × sin(phase), so Tone1 can act as a DC level source. RX: DSP reset.

<a id="field-bk4829-31-1-4"></a>
**Bits 4 · `TX_DEAFEN_4` — TX deafen**

TX: 7 or 4 leaves no carrier within 100 kHz.

<a id="field-bk4829-31-1-5"></a>
**Bits 3 · `COMPANDER` — Compander enable**

RX: a fixed expander of about 1:2 (1.8-1.9 dB per dB), unity near 2.3 kHz deviation at 1 kHz; [REG_28](reg-28.md)'s ratio fields do not change it.

<a id="field-bk4829-31-1-6"></a>
**Bits 2 · `VOX_ENABLE` — VOX enable**

Not measured; assumed as on the BK4819.

<a id="field-bk4829-31-1-8"></a>
**Bits 0 · `AM_DEMOD` — AM demodulator enable**

0 = AM demodulator enable (AM mode; FM tones drop by more than 40 dB)

---

[Previous: REG_30](reg-30.md) · [Next: REG_32](reg-32.md)
