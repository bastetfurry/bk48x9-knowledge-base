# REG_74 — TX 3 kHz response coefficients a1, a2

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-74.md) · [Differences](../differences.md)

**Reset:** `0xF50B`

**Notes**

3 kHz stage of the TX mic-audio response equaliser (the 300 Hz stage is [REG_44](reg-44.md)/[REG_45](reg-45.md); the RX counterpart is [REG_75](reg-75.md), with the same law). It is a two-pole all-pole filter: H(z) = 1 / (1 + a1 z^-1 + a2 z^-2), a1 = [REG_74&lt;15:8&gt;](reg-74.md#field-bk4819-74-0-0), a2 = [REG_74&lt;7:0&gt;](reg-74.md#field-bk4819-74-0-1), both signed / 64, at f_s = 25.3 kHz (26 MHz / 1024 within 0.5 %). Mic tones from 425 to 3125 Hz fit the model within 0.22 dB rms over eight settings; the byte-swapped reading does not fit. Examples, gain relative to 0xF50B: 0xE61C +0.4 dB at 1.9 kHz and +1.6 dB at 3.1 kHz; 0xCC35 +1.2 / +4.9 dB; 0xC820 +4 to +7 dB rising; resonators 0xA728 (peak +14.6 dB near 1.7 kHz), 0xB528 (+11 dB near 2.7 kHz), 0xAE30 (+13 dB near 2.8 kHz). The stage acts on the mic path only, and only while the [REG_2B](reg-2B.md) TX filters are on: with [REG_2B&lt;2:0&gt;](reg-2B.md) = 7 it has no effect. Whether Tone1 passes through it on this chip is not tested. Poles on or outside the unit circle (for example 0xC000 at a pole of z = 1, 0x7FFF) do not give a usable response: 0x7FFF cuts the band by 13-21 dB instead of the model's 10 dB. Large lifts drive the TX chain into limiting; on the UV-K5 V1 ([REG_40](reg-40.md) = 0x34D0) that starts at about 1.6-2 kHz deviation. Measured on the UV-K5 V1, in TX, with the firmware held.

**Usage**

Pick a1 = -a2 for unity gain at DC; a1 more negative than -a2 raises the treble (0xE61C, 0xD42D, 0xCC35 step up the 3 kHz gain). Keep the poles inside the unit circle (a2 < 1 and |a1| < 1 + a2). Leave headroom for lifts: the stage comes before the deviation limiting. The new value takes effect at once in TX.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`TX_3KHZ_A1`](#field-bk4819-74-0-0) | `rw` / `rw` | `0b11110101`<br>`0xF5` | Filter coefficient a1, signed byte / 64. |
| `7:0`<br>`0x00FF` | [`TX_3KHZ_A2`](#field-bk4819-74-0-1) | `rw` / `rw` | `0b00001011`<br>`0x0B` | Filter coefficient a2, signed byte / 64. |

<a id="field-bk4819-74-0-0"></a>
**Bits 15:8 · `TX_3KHZ_A1` — TX 3 kHz coefficient a1**

First feedback coefficient a1 of the two-pole all-pole stage H(z) = 1 / (1 + a1 z^-1 + a2 z^-2). Two's-complement byte divided by 64 (range -2.0 to +1.98). 0xF50B gives a1 = -11/64. More negative a1 lifts the band, more positive a1 cuts it (with a2 = 0: 0xC000 about +12 dB at 1 kHz, 2000 and 4000 about -3.5 and -6 dB across the band).

<a id="field-bk4819-74-0-1"></a>
**Bits 7:0 · `TX_3KHZ_A2` — TX 3 kHz coefficient a2**

Second feedback coefficient a2 of the same stage. Two's-complement byte divided by 64. 0xF50B gives a2 = 11/64 (poles at |z| about 0.415, unity gain at DC). With a1 = 0: 0x0020 about -3 dB flat, 0x00E0 a low-frequency lift (+5.7 dB at 425 Hz falling to -2 dB at 3.1 kHz). Keep a1 about -a2 for unity gain at DC.

---

[Previous: REG_73](reg-73.md) · [Next: REG_75](reg-75.md)
