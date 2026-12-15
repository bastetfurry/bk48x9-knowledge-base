# REG_51 — CTCSS/CDCSS TX control

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-51.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

The same law as the BK4819 within 0.1 dB at every code tested: (32 + bits 4:0) × 2^(bits 6:5) up to 0x60, clipping above (0x70 -0.9 dB, 0x7F -2.7 dB); 0x00 is 12 dB below 0x40, not off. (UV-K1 at 0x40: about 350 Hz.) SUB_AUDIO_23_24BIT, SUB_AUDIO_1050HZ, SUB_AUDIO_AUTO_CDCSS_BW, SUB_AUDIO_AUTO_CTCSS_BW: Measured between a UV-K5 V1 (BK4819) and a UV-K1 (BK4829), each receiving the other, 3 rounds in different orders, status read from [REG_0C](reg-0C.md).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`SUB_AUDIO_TX_EN`](#field-bk4829-51-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | 1 sends sub-audio in TX (CTCSS or CDCSS). |
| `14`<br>`0x4000` | [`GPIO6_CDCSS`](#field-bk4829-51-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | 1 takes the CDCSS bit stream from GPIO6. |
| `13`<br>`0x2000` | [`SUB_AUDIO_POLARITY`](#field-bk4829-51-1-2) | `rw` / `rw` | `0b0`<br>`0x0` | CDCSS TX polarity; inverted against the BK4819. |
| `12`<br>`0x1000` | [`SUB_AUDIO_SELECT`](#field-bk4829-51-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = CTCSS, 0 = CDCSS. |
| `11`<br>`0x0800` | [`SUB_AUDIO_23_24BIT`](#field-bk4829-51-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | CDCSS code length: 1 = 24 bit, 0 = 23 bit (RX and TX). |
| `10`<br>`0x0400` | [`SUB_AUDIO_1050HZ`](#field-bk4829-51-1-5) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = the CTCSS detector looks for 4 × the [REG_07](reg-07.md) frequency (1050 Hz with 262.5 Hz set). |
| `9`<br>`0x0200` | [`SUB_AUDIO_AUTO_CDCSS_BW`](#field-bk4829-51-1-6) | `rw` / `rw` | `0b0`<br>`0x0` | No observed effect on CDCSS detection (bit-rate offsets up to 5 %). |
| `8`<br>`0x0100` | [`SUB_AUDIO_AUTO_CTCSS_BW`](#field-bk4829-51-1-7) | `rw` / `rw` | `0b0`<br>`0x0` | No clear effect; only differs at the edge of the detection window. |
| `7`<br>`0x0080` | [`UNDOCUMENTED7`](#field-bk4829-51-1-8) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `6:5`<br>`0x0060` | [`SUB_AUDIO_GAIN1_EXP`](#field-bk4829-51-1-9) | `rw` / `rw` | `0b00`<br>`0x0` | Gain exponent bits 6:5; each step doubles the level. |
| `4:0`<br>`0x001F` | [`SUB_AUDIO_GAIN1_LIN`](#field-bk4829-51-1-10) | `rw` / `rw` | `0b00000`<br>`0x00` | Gain linear part bits 4:0; (32 + value) factor. |

<a id="field-bk4829-51-1-0"></a>
**Bits 15 · `SUB_AUDIO_TX_EN` — TX CTCSS/CDCSS enable**

As on the BK4819.

<a id="field-bk4829-51-1-1"></a>
**Bits 14 · `GPIO6_CDCSS` — GPIO6 as CDCSS input**

Not measured; assumed as on the BK4819.

<a id="field-bk4829-51-1-2"></a>
**Bits 13 · `SUB_AUDIO_POLARITY` — CDCSS TX polarity**

Inverted against the BK4819: 0 sends the complement of the [REG_08](reg-08.md) word, 1 sends it as written (1 = frequency above the carrier). To put the same code on the air as a BK4819, set this bit the other way.

<a id="field-bk4829-51-1-3"></a>
**Bits 12 · `SUB_AUDIO_SELECT` — CTCSS/CDCSS select**

As on the BK4819.

<a id="field-bk4829-51-1-4"></a>
**Bits 11 · `SUB_AUDIO_23_24BIT` — 23/24-bit code select (Beken doc)**

1 = 24-bit CDCSS, 0 = 23-bit, for detection and TX. A receiver with 1 set no longer detects a 23-bit sender of the same code, and detects a sender that also has 1 set. A BK4829 receiver in 23-bit mode also flagged a BK4819 sending in 24-bit mode. Conditions: see the layout notes.

<a id="field-bk4829-51-1-5"></a>
**Bits 10 · `SUB_AUDIO_1050HZ` — 1050 Hz detection (Beken doc)**

With 1 set and [REG_07](reg-07.md) = 262.5 Hz (CTCSS mode), a 1050 Hz audio tone is flagged as a CTCSS match ([REG_0C&lt;10&gt;](reg-0C.md#field-bk4829-0C-1-4)) within about 0.1-0.2 s, and [REG_68](reg-68.md) reads 262.4 Hz (the tone / 4); 1000 Hz is not flagged, and a real 262.5 Hz CTCSS tone is no longer flagged. With 0 the 1050 Hz tone is not flagged. Conditions: see the layout notes.

<a id="field-bk4829-51-1-6"></a>
**Bits 9 · `SUB_AUDIO_AUTO_CDCSS_BW` — Auto CDCSS bandwidth (Beken doc)**

Documented as auto CDCSS bandwidth (1 = disable). No observed effect: with 0 or 1 the receiver flagged D023N sent at 1.00, 1.02 and 1.05 times the nominal 134.4 Hz bit rate, every read. Conditions: see the layout notes.

<a id="field-bk4829-51-1-7"></a>
**Bits 8 · `SUB_AUDIO_AUTO_CTCSS_BW` — Auto CTCSS bandwidth (Beken doc)**

Documented as auto CTCSS bandwidth (1 = disable). No clear effect: with 0 or 1 a tone 0-1 Hz off the set 88.5 Hz is flagged and one 2.5 Hz or more off is not. At 1.5 Hz off (the edge) the results differ between rounds, so no direction is established. Conditions: see the layout notes.

<a id="field-bk4829-51-1-8"></a>
**Bits 7 · `UNDOCUMENTED7` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-51-1-9"></a>
**Bits 6:5 · `SUB_AUDIO_GAIN1_EXP` — Sub-audio gain exponent**

Upper two bits of the floating gain code; same law as the BK4819, each step doubles the level.

<a id="field-bk4829-51-1-10"></a>
**Bits 4:0 · `SUB_AUDIO_GAIN1_LIN` — Sub-audio gain linear part**

Lower five bits of the floating gain code: same law as the BK4819, (32 + bits 4:0) × 2^(bits 6:5).

---

[Previous: REG_50](reg-50.md) · [Next: REG_52](reg-52.md)
