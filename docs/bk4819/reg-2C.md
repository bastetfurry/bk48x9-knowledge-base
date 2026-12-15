# REG_2C — Undocumented (AF filters and gains)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-2C.md) · [Differences](../differences.md)

**Reset:** `0x5B05`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`RX_LOW_CUT`](#field-bk4819-2C-0-0) | `rw` / `rw` | `0b01`<br>`0x1` | No observed effect on the BK4819 RX audio (all four values). |
| `13:12`<br>`0x3000` | [`UNDOCUMENTED13_12`](#field-bk4819-2C-0-1) | `rw` / `rw` | `0b01`<br>`0x1` | No function described; reset 0x5B05. |
| `11:10`<br>`0x0C00` | [`TX_GAIN`](#field-bk4819-2C-0-2) | `rw` / `rw` | `0b10`<br>`0x2` | TX gain, 12 dB per step; firmware code 1. |
| `9:6`<br>`0x03C0` | [`UNDOCUMENTED9_6`](#field-bk4819-2C-0-3) | `rw` / `rw` | `0b1100`<br>`0xC` | No function described; reset 0x5B05. |
| `5:2`<br>`0x003C` | [`TX_LF_LIFT`](#field-bk4819-2C-0-4) | `rw` / `rw` | `0b0001`<br>`0x1` | Low-frequency lift; code 2/4/8 gives +7/+13/+21 dB at 300 Hz. |
| `1:0`<br>`0x0003` | [`UNDOCUMENTED1_0`](#field-bk4819-2C-0-5) | `rw` / `rw` | `0b01`<br>`0x1` | No function described; reset 0x5B05. |

<a id="field-bk4819-2C-0-0"></a>
**Bits 15:14 · `RX_LOW_CUT` — RX low cut**

No observed effect: from the radio's 01, values 00, 10 and 11 leave the received tone within 0.6 dB at 300, 1000 and 3000 Hz, and the noise spectrum (50 Hz-20 kHz) within 1.6 dB. The BK4829's low cut (10/11 cut 400 Hz by about 7 dB) does not appear on this chip. Measured on the UV-K5 V1 in RX under register hold: a UV-K1 sends Tone1 at 300, 1000 and 3000 Hz (strong signal, RSSI about 290-297), the radio's AF output recorded; each value between two references, at least 3 rounds in different orders. The same path resolves [REG_54](reg-54.md)/55 response changes of a few tenths of a dB.

<a id="field-bk4819-2C-0-1"></a>
**Bits 13:12 · `UNDOCUMENTED13_12` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2C-0-2"></a>
**Bits 11:10 · `TX_GAIN` — TX gain**

TX gain, 12 dB per step, on the mic and Tone1 alike; firmware code 1 (baseline). Relative to 1: 0 +12, 2 -12, 3 -24 dB.

<a id="field-bk4819-2C-0-3"></a>
**Bits 9:6 · `UNDOCUMENTED9_6` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2C-0-4"></a>
**Bits 5:2 · `TX_LF_LIFT` — TX low-frequency lift**

A low-frequency lift on the mic and Tone1, independent of level; the firmware uses code 1 (baseline), and code 0 behaves the same. Code 2 / 4 / 8 at 300 Hz: +7 / +13 / +21 dB; at 2 kHz: +4 / +6 / +6 dB.

<a id="field-bk4819-2C-0-5"></a>
**Bits 1:0 · `UNDOCUMENTED1_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2B](reg-2B.md) · [Next: REG_2D](reg-2D.md)
