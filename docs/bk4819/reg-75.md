# REG_75 — RX 3 kHz response coefficients a1, a2

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-75.md) · [Differences](../differences.md)

**Reset:** `0xF50B`

**Notes**

3 kHz stage of the RX audio response equaliser (the 300 Hz stage is [REG_54](reg-54.md)/[REG_55](reg-55.md); the TX counterpart is [REG_74](reg-74.md)). It is a two-pole all-pole filter: H(z) = 1 / (1 + a1 z^-1 + a2 z^-2), a1 = [REG_75&lt;15:8&gt;](reg-75.md#field-bk4819-75-0-0), a2 = [REG_75&lt;7:0&gt;](reg-75.md#field-bk4819-75-0-1), both signed / 64, at f_s = 25.39 kHz (26 MHz / 1024). The model fits within 0.1 dB from 625 to 3125 Hz. Gain at 3 kHz relative to 0xF50B, with a1 about -a2 (unity at DC): 0xFA02 -0.3 dB, 0xE61C +1.3 dB, 0xD42D +3.6 dB, 0xCC35 +4.4 dB. 0x0000 is near flat (300 Hz 0.0 dB, 3 kHz -1.1 dB). 2000 and 4000 lower the whole band by 3.5 and 6.0 dB. 0xC000 puts a pole at z = 1: the audio overloads (harmonics, 3 kHz down 35-39 dB). 0x7FFF cuts the band 12-14 dB and oscillates; the model puts that at f_s/2 (12.7 kHz), but 6347 Hz was observed, so the cause is not settled. Measured on the UV-K5 V1 in RX with the firmware held.

**Usage**

To raise the treble, pick a1 = -a2 with a1 more negative (for example 0xE61C, 0xD42D, 0xCC35). Avoid poles on or outside the unit circle (for example 0xC000, 0x7FFF): the stage overloads or oscillates. The new value takes effect immediately in RX.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`RX_3KHZ_A1`](#field-bk4819-75-0-0) | `rw` / `rw` | `0b11110101`<br>`0xF5` | Filter coefficient a1, signed byte / 64. |
| `7:0`<br>`0x00FF` | [`RX_3KHZ_A2`](#field-bk4819-75-0-1) | `rw` / `rw` | `0b00001011`<br>`0x0B` | Filter coefficient a2, signed byte / 64. |

<a id="field-bk4819-75-0-0"></a>
**Bits 15:8 · `RX_3KHZ_A1` — RX 3 kHz coefficient a1**

First feedback coefficient a1 of the two-pole all-pole stage H(z) = 1 / (1 + a1 z^-1 + a2 z^-2). Two's-complement byte divided by 64 (range -2.0 to +1.98). 0xF50B gives a1 = -11/64.

<a id="field-bk4819-75-0-1"></a>
**Bits 7:0 · `RX_3KHZ_A2` — RX 3 kHz coefficient a2**

Second feedback coefficient a2 of the same stage. Two's-complement byte divided by 64. 0xF50B gives a2 = 11/64 (poles at |z| about 0.415). Keep a1 about -a2 for unity gain at DC.

---

[Previous: REG_74](reg-74.md) · [Next: REG_76](reg-76.md)
