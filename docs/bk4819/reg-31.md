# REG_31 — Function enables

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-31.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

TX_DEAFEN_7, TX_DEAFEN_4: An early RT-890 run reported broadband noise in place of the tone for 4 and 7 (not re-run).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`NO_EFFECT15_8`](#field-bk4819-31-0-0) | `rw` / `rw` | `0b00000000`<br>`0x00` | No effect of any single bit on RX audio, raw taps or FSK. |
| `7`<br>`0x0080` | [`TX_DEAFEN_7`](#field-bk4819-31-0-1) | `rw` / `rw` | `0b0`<br>`0x0` | TX deafen bit 7: no carrier within 100 kHz; RX deafens. |
| `6`<br>`0x0040` | [`UNDOCUMENTED6`](#field-bk4819-31-0-2) | `rw` / `rw` | `0b0`<br>`0x0` | TX: 6 = 1 mutes both tone generators; 2: no TX effect. |
| `5`<br>`0x0020` | [`DSP_RESET`](#field-bk4819-31-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | Held: tones silent and DC output; RX DSP reset. |
| `4`<br>`0x0010` | [`TX_DEAFEN_4`](#field-bk4819-31-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | TX deafen bit 4: no carrier within 100 kHz; RX deafens. |
| `3`<br>`0x0008` | [`COMPANDER`](#field-bk4819-31-0-5) | `rw` / `rw` | `0b0`<br>`0x0` | Enables the RX expander ([REG_28](reg-28.md)) and the TX compressor ([REG_29](reg-29.md)); off = 1:1. |
| `2`<br>`0x0004` | [`VOX_ENABLE`](#field-bk4819-31-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables VOX detection; [REG_64](reg-64.md) then tracks the mic. |
| `1`<br>`0x0002` | [`SCRAMBLER`](#field-bk4819-31-0-7) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = scrambler (doc; Tone1 frequency word sets the inversion frequency). |
| `0`<br>`0x0001` | [`AM_DEMOD`](#field-bk4819-31-0-8) | `rw` / `rw` | `0b0`<br>`0x0` | 0 is not needed for AM: AF select mode 7 suffices. |

<a id="field-bk4819-31-0-0"></a>
**Bits 15:8 · `NO_EFFECT15_8` — No effect found (RX, single bits)**

No effect of any single bit on RX audio, raw taps or FSK reception.

<a id="field-bk4819-31-0-1"></a>
**Bits 7 · `TX_DEAFEN_7` — TX deafen**

TX (UV-K5 V1): 7 or 4 leaves no carrier within 100 kHz; 6 mutes the tones; 5, see the next field. RX: each deafens the receiver (squelch closes). TX (UV-K5 V1): each leaves no carrier within 100 kHz of the channel (wider offsets not checked). This holds for [REG_31&lt;4&gt;](reg-31.md#field-bk4819-31-0-4), [REG_31&lt;7&gt;](reg-31.md#field-bk4819-31-0-1) and [REG_1E&lt;11:10&gt;](reg-1E.md#field-bk4819-1E-0-2) = 00/01/10. The carrier returns when the bit is restored. Where the power goes is not known: do not use these in TX. Conditions: see the layout notes.

<a id="field-bk4819-31-0-2"></a>
**Bits 6 · `UNDOCUMENTED6` — Undocumented**

See the [REG_31&lt;6&gt;](reg-31.md#field-bk4819-31-0-2) TX field. TX (UV-K5 V1): 6 = 1 mutes both tone generators (-38 to -49 dB at 1 and 2.5 kHz), carrier unchanged. 2: no TX effect. An early RT-890 run reported 6 as a high-pass (-26 dB at 1 kHz).

<a id="field-bk4819-31-0-3"></a>
**Bits 5 · `DSP_RESET` — Tone1 phase / DSP reset**

Undocumented. TX: while held, both tone generators are silent and the output sits at a DC level of random size; [REG_6F](reg-6F.md) reads 0x0000. A pulse (set, then clear) has no visible effect on a running tone. RX: resets the DSP (all outputs zero while set).

<a id="field-bk4819-31-0-4"></a>
**Bits 4 · `TX_DEAFEN_4` — TX deafen**

TX (UV-K5 V1): 7 or 4 leaves no carrier within 100 kHz. Conditions: see the layout notes.

<a id="field-bk4819-31-0-5"></a>
**Bits 3 · `COMPANDER` — Compander enable**

Enables the RX expander ([REG_28](reg-28.md)) and the TX compressor ([REG_29](reg-29.md)). Off = 1:1.

<a id="field-bk4819-31-0-6"></a>
**Bits 2 · `VOX_ENABLE` — VOX enable**

1 = VOX detection on; [REG_64](reg-64.md) then tracks the mic, also in RX. 0: [REG_64](reg-64.md) reads 3.

<a id="field-bk4819-31-0-7"></a>
**Bits 1 · `SCRAMBLER` — Scrambler**

1 = scrambler (doc; Tone1 frequency word sets the inversion frequency)

<a id="field-bk4819-31-0-8"></a>
**Bits 0 · `AM_DEMOD` — AM demodulator enable**

0 is not needed for AM on the BK4819: AF select mode 7 suffices.

---

[Previous: REG_30](reg-30.md) · [Next: REG_32](reg-32.md)
