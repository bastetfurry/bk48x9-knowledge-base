# REG_2F — AF attenuators and gains (layout differs per chip)

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-2F.md) · [Differences](../differences.md)

**Reset:** `0x98D8`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4829-2F-1-0) | `rw` / `rw` | `0b1`<br>`0x1` | No effect on RX audio (±0.1 dB); TX not tested. |
| `14`<br>`0x4000` | [`UNDOCUMENTED14`](#field-bk4829-2F-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x98D8. |
| `13:12`<br>`0x3000` | [`RX_AF_GAIN_13_12`](#field-bk4829-2F-1-2) | `rw` / `rw` | `0b01`<br>`0x1` | [REG_2F&lt;13:12&gt;](reg-2F.md#field-bk4829-2F-1-2) relative to 01: 00 -14.7, 11 +6.6 dB. |
| `11:9`<br>`0x0E00` | [`RX_AF_GAIN`](#field-bk4829-2F-1-3) | `rw` / `rw` | `0b100`<br>`0x4` | [REG_2F&lt;11:9&gt;](reg-2F.md#field-bk4829-2F-1-3) about 2 dB per step; default 100; 000 -7.6 to 111 +5.9 dB. |
| `8:6`<br>`0x01C0` | `AF_ATTEN_8_6` | `rw` / `rw` | `0b011`<br>`0x3` | Not an attenuator here: bit 8 adds about +0.8 dB. |
| `5`<br>`0x0020` | [`UNDOCUMENTED5`](#field-bk4829-2F-1-5) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x98D8. |
| `4`<br>`0x0010` | [`UNDOCUMENTED4`](#field-bk4829-2F-1-6) | `rw` / `rw` | `0b1`<br>`0x1` | No effect on RX audio (±0.1 dB); TX not tested. |
| `3:0`<br>`0x000F` | [`UNDOCUMENTED3_0`](#field-bk4829-2F-1-7) | `rw` / `rw` | `0b1000`<br>`0x8` | No function described; reset 0x98D8. |

<a id="field-bk4829-2F-1-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented (no effect in RX)**

No effect on RX audio (±0.1 dB, 2 runs); TX not tested.

<a id="field-bk4829-2F-1-1"></a>
**Bits 14 · `UNDOCUMENTED14` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2F-1-2"></a>
**Bits 13:12 · `RX_AF_GAIN_13_12` — RX AF gain, high bits**

[REG_2F&lt;13:12&gt;](reg-2F.md#field-bk4829-2F-1-2) relative to 01: 00 -14.7, 11 +6.6 dB

<a id="field-bk4829-2F-1-3"></a>
**Bits 11:9 · `RX_AF_GAIN` — RX AF gain**

RX AF gain: [REG_2F&lt;11:9&gt;](reg-2F.md#field-bk4829-2F-1-3) about 2 dB per step (default 100; 000 -7.6 to 111 +5.9 dB). TX Tone1 is not affected.

<a id="field-bk4829-2F-1-5"></a>
**Bits 5 · `UNDOCUMENTED5` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2F-1-6"></a>
**Bits 4 · `UNDOCUMENTED4` — Undocumented (no effect in RX)**

No effect on RX audio (±0.1 dB, 2 runs); TX not tested.

<a id="field-bk4829-2F-1-7"></a>
**Bits 3:0 · `UNDOCUMENTED3_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2E](reg-2E.md) · [Next: REG_30](reg-30.md)
