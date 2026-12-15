# REG_43 — Filter bandwidths and bandwidth mode

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-43.md) · [Differences](../differences.md)

**Reset:** `0x4048`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`RX_MUTE`](#field-bk4829-43-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | 15 = 1 mutes RX audio (at least -41 dB at 1 kHz); 14 changes the level by less than 1 dB. |
| `14:12`<br>`0x7000` | [`CHANNEL_FILTER`](#field-bk4829-43-1-1) | `rw` / `rw` | `0b100`<br>`0x4` | RX channel filter; steady-state, 0.5-1.5 kHz wider than the BK4819. |
| `11:9`<br>`0x0E00` | [`WEAK_FILTER`](#field-bk4829-43-1-2) | `rw` / `rw` | `0b000`<br>`0x0` | RX weak-signal filter below the [REG_4B&lt;11:8&gt;](reg-4B.md#field-bk4829-4B-1-2) threshold; also sets the RSSI bandwidth. |
| `8:6`<br>`0x01C0` | [`TX_LPF2`](#field-bk4829-43-1-3) | `rw` / `rw` | `0b001`<br>`0x1` | TX low-pass LPF2, narrowest 011 to widest 111. |
| `5:4`<br>`0x0030` | [`BW_MODE`](#field-bk4829-43-1-4) | `rw` / `rw` | `0b00`<br>`0x0` | RX: 10/11 wide; TX: 10/11 +6 dB, 00 = 01. |
| `3`<br>`0x0008` | [`NO_EFFECT3`](#field-bk4829-43-1-5) | `rw` / `rw` | `0b1`<br>`0x1` | No effect on TX tones (±0.1 dB, 3/3). |
| `2`<br>`0x0004` | `AF_GAIN_6DB` | `rw` / `rw` | `0b0`<br>`0x0` | About +5.4 dB, flat (400 Hz to 2.5 kHz). |
| `1:0`<br>`0x0003` | [`UNDOCUMENTED1_0`](#field-bk4829-43-1-7) | `rw` / `rw` | `0b00`<br>`0x0` | No function described; reset 0x4048. |

<a id="field-bk4829-43-1-0"></a>
**Bits 15 · `RX_MUTE` — RX mute**

15 = 1 mutes RX audio (at least -41 dB at 1 kHz); 14 changes the level by less than 1 dB. A second K1 run at 1 kHz: base audio rms 59.7-62.0 / a1 76.6-79.7; [REG_43&lt;15&gt;](reg-43.md#field-bk4829-43-1-0) = 1 rms 1.1-2.1 / a1 0.1-0.2, RSSI unchanged 301-302, 3/3.

<a id="field-bk4829-43-1-1"></a>
**Bits 14:12 · `CHANNEL_FILTER` — RX channel filter**

Normal (steady-state) channel filter, after the RSSI tap. -6 dB one-sided width: 0 3.20, 1 3.71, 2 4.41, 3 4.91, 4 5.61, 5 6.25, 6 6.67, 7 6.94 kHz (AFC off). 0.5-1.5 kHz wider than the BK4819 at each code. 3 kHz tone: code 0 -3.5, 1 -1.2 dB, 2-7 within 0.3 dB.

<a id="field-bk4829-43-1-2"></a>
**Bits 11:9 · `WEAK_FILTER` — RX weak-signal filter**

Weak-signal filter, in force below the [REG_4B&lt;11:8&gt;](reg-4B.md#field-bk4829-4B-1-2) threshold and for about 40 ms after every [REG_30](reg-30.md) restart (read RSSI at least 0.1 s after a retune). It also sets the bandwidth the RSSI is measured in. -6 dB half-width: 0 3.45, 1 4.00, 2 4.58, 3 5.3, 4 6.15, 5 6.74, 6 7.29, 7 7.72 kHz (x2 in wide). Not in the audio path above the threshold.

<a id="field-bk4829-43-1-3"></a>
**Bits 8:6 · `TX_LPF2` — TX low-pass LPF2**

Same order on the tone path: -3 dB at 000 3.26, 001 2.81, 010 3.07, 011 2.61 kHz; 100-111 about 4.4-4.8 kHz, splitting above 5 kHz in the BK4819's order.

<a id="field-bk4829-43-1-4"></a>
**Bits 5:4 · `BW_MODE` — Bandwidth mode**

RX: Wide (10/11): audio about -4 to -5 dB, channel filter widths x2, the AFC scale halves (0.842 Hz/count). TX: 10 and 11: +6.0 dB deviation; 00 and 01 identical.

<a id="field-bk4829-43-1-5"></a>
**Bits 3 · `NO_EFFECT3` — No effect found (TX tones)**

No effect on TX tones (±0.1 dB, 3/3, re-run).

<a id="field-bk4829-43-1-7"></a>
**Bits 1:0 · `UNDOCUMENTED1_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_42](reg-42.md) · [Next: REG_44](reg-44.md)
