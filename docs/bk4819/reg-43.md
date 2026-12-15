# REG_43 — Filter bandwidths and bandwidth mode

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-43.md) · [Differences](../differences.md)

**Reset:** `0x4048`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`RX_MUTE`](#field-bk4819-43-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | No observed effect on the BK4819 RX audio. |
| `14:12`<br>`0x7000` | [`CHANNEL_FILTER`](#field-bk4819-43-0-1) | `rw` / `rw` | `0b100`<br>`0x4` | RX channel filter; one-sided -6 dB width by code 2.74-6.4 kHz. |
| `11:9`<br>`0x0E00` | [`WEAK_FILTER`](#field-bk4819-43-0-2) | `rw` / `rw` | `0b000`<br>`0x0` | RX weak-signal filter; used instead of [REG_43&lt;14:12&gt;](reg-43.md#field-bk4819-43-0-1) below the [REG_4B&lt;11:8&gt;](reg-4B.md#field-bk4819-4B-0-2) threshold. |
| `8:6`<br>`0x01C0` | [`TX_LPF2`](#field-bk4819-43-0-3) | `rw` / `rw` | `0b001`<br>`0x1` | TX low-pass LPF2, narrowest 011 to widest 111. |
| `5:4`<br>`0x0030` | [`BW_MODE`](#field-bk4819-43-0-4) | `rw` / `rw` | `0b00`<br>`0x0` | RX: 00 narrow, 01 = 00, 10/11 wide; TX: 10 doubles deviation. |
| `3`<br>`0x0008` | [`NO_EFFECT3`](#field-bk4819-43-0-5) | `rw` / `rw` | `0b1`<br>`0x1` | No effect found in RX. |
| `2`<br>`0x0004` | [`AF_GAIN_6DB`](#field-bk4819-43-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | +6.0 dB, flat (1 and 3 kHz), before the raw demodulator taps; compresses above about 1 kHz deviation. |
| `1:0`<br>`0x0003` | [`UNDOCUMENTED1_0`](#field-bk4819-43-0-7) | `rw` / `rw` | `0b00`<br>`0x0` | No function described; reset 0x4048. |

<a id="field-bk4819-43-0-0"></a>
**Bits 15 · `RX_MUTE` — RX mute**

No observed effect: 1 leaves the received tone within 0.4 dB at 300, 1000 and 3000 Hz (4 rounds), and the noise unchanged. The BK4829's RX mute (at least -41 dB) does not appear on this chip; use [REG_47&lt;11:8&gt;](reg-47.md#field-bk4819-47-0-4) = 0 to mute. Measured on the UV-K5 V1 in RX under register hold: a UV-K1 sends Tone1 at 300, 1000 and 3000 Hz (strong signal, RSSI about 290-297), the radio's AF output recorded; each value between two references, at least 3 rounds in different orders. The same path resolves [REG_54](reg-54.md)/55 response changes of a few tenths of a dB.

<a id="field-bk4819-43-0-1"></a>
**Bits 14:12 · `CHANNEL_FILTER` — RX channel filter**

Signal-path channel filter (doc 1.7-4.5 kHz, x2 in wide mode). One-sided -6 dB width by code: 0 2.74, 1 3.17, 2 3.60, 3 4.19, 4 5.21, 5 5.75, 6 about 6.0, 7 above 6.4 kHz. 3 kHz tone re code 3: 0 -7.6, 1 -3.6, 2 -1.0 dB, 4-7 +0.2 dB; 1 kHz unchanged. The RSSI ([REG_67](reg-67.md)) is read after it. With codes 3 and 7 a carrier 3 kHz or more off centre raises the glitch count and closes the squelch; code 0 passes it to 4-5 kHz.

<a id="field-bk4819-43-0-2"></a>
**Bits 11:9 · `WEAK_FILTER` — RX weak-signal filter**

Channel filter used instead of [REG_43&lt;14:12&gt;](reg-43.md#field-bk4819-43-0-1) when the signal is weak (below the [REG_4B&lt;11:8&gt;](reg-4B.md#field-bk4819-4B-0-2) threshold, with [REG_4B&lt;12&gt;](reg-4B.md#field-bk4819-4B-0-1) = 1). Set equal to [REG_43&lt;14:12&gt;](reg-43.md#field-bk4819-43-0-1) to stop the narrowing. Example: code 0 at RSSI 202-223: 3 kHz -8.4 dB, 1 kHz unchanged, less noise. Above the threshold it has no effect.

<a id="field-bk4819-43-0-3"></a>
**Bits 8:6 · `TX_LPF2` — TX low-pass LPF2**

TX audio low-pass, mic and tones. Order narrow to wide: 011 < 001 (firmware) < 010 < 000 < 100 < 101 < 110 < 111. -3 dB corners (mic path, absolute): 011 2.67, 001 2.87, 010 3.10, 000 3.35, 100 4.53, 101 4.81, 110 5.03, 111 5.10 kHz. The doc's values are wrong for 011 (doc 3.5) and the 100-111 order is reversed. Bypassed when [REG_47&lt;0&gt;](reg-47.md#field-bk4819-47-0-9) = 1. No RX effect.

<a id="field-bk4819-43-0-4"></a>
**Bits 5:4 · `BW_MODE` — Bandwidth mode**

RX: 00 = 12.5 kHz (narrow), 01 = 6.25 kHz per the doc but measured identical to 00, 10 = 25/20 kHz (wide), 11 = same as 10. Wide in RX: audio about -6 dB (compensates the doubled deviation), channel filter widths and the [REG_3D](reg-3D.md) shift x2, the AFC scale halves (2.81 Hz/count) and its pull-in widens from about ±3.4 to at least ±5 kHz. Narrow distorts above about 2.7 kHz deviation; wide stays linear to at least 3.7 kHz. TX: 10 (wide) doubles the deviation (+6.1 dB) at all frequencies and levels; the same [REG_40](reg-40.md) value serves wide and narrow.

<a id="field-bk4819-43-0-5"></a>
**Bits 3 · `NO_EFFECT3` — No effect found (RX)**

No effect found in RX (no signal, strong, overload, weak).

<a id="field-bk4819-43-0-6"></a>
**Bits 2 · `AF_GAIN_6DB` — AF +6 dB after demodulation**

+6.0 dB, flat (1 and 3 kHz), acting before the raw demodulator taps. Compresses above about 1 kHz deviation.

<a id="field-bk4819-43-0-7"></a>
**Bits 1:0 · `UNDOCUMENTED1_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_42](reg-42.md) · [Next: REG_44](reg-44.md)
