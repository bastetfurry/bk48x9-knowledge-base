# REG_2F — AF attenuators and gains (layout differs per chip)

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-2F.md) · [Differences](../differences.md)

**Reset:** `0xF49B`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | `UNDOCUMENTED15` | `rw` / `rw` | `0b1`<br>`0x1` | No effect on RX audio; TX not tested. |
| `14`<br>`0x4000` | [`UNDOCUMENTED14`](#field-bk4819-2F-0-1) | `rw` / `rw` | `0b1`<br>`0x1` | No function described; reset 0xF49B. |
| `13:12`<br>`0x3000` | [`UNDOCUMENTED13_12`](#field-bk4819-2F-0-2) | `rw` / `rw` | `0b11`<br>`0x3` | No effect on RX audio; TX not tested. |
| `11:9`<br>`0x0E00` | [`TX_ATTEN`](#field-bk4819-2F-0-3) | `rw` / `rw` | `0b010`<br>`0x2` | TX attenuator, 6 dB per step (BK4819 only). |
| `8:6`<br>`0x01C0` | [`RX_AF_ATTEN`](#field-bk4819-2F-0-4) | `rw` / `rw` | `0b010`<br>`0x2` | RX audio attenuator, 6 dB per step, flat across the band; bit 7 is part of the field. |
| `5`<br>`0x0020` | [`UNDOCUMENTED5`](#field-bk4819-2F-0-5) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0xF49B. |
| `4`<br>`0x0010` | `UNDOCUMENTED4` | `rw` / `rw` | `0b1`<br>`0x1` | No effect on RX audio; TX not tested. |
| `3:0`<br>`0x000F` | [`UNDOCUMENTED3_0`](#field-bk4819-2F-0-7) | `rw` / `rw` | `0b1011`<br>`0xB` | No function described; reset 0xF49B. |

<a id="field-bk4819-2F-0-1"></a>
**Bits 14 · `UNDOCUMENTED14` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2F-0-2"></a>
**Bits 13:12 · `UNDOCUMENTED13_12` — Undocumented (no effect in RX)**

No effect on RX audio: codes 0-3 within ±0.1 dB (UV-K5 V1); TX not tested. Unlike the BK4829, these bits are not an RX AF gain here.

<a id="field-bk4819-2F-0-3"></a>
**Bits 11:9 · `TX_ATTEN` — TX attenuator**

TX attenuator, 6 dB per step, mic and Tone1 alike; firmware code 2 (baseline). Relative to 2: 0 +12, 1 +6, 3 -6, 4 -12, 5 -18, 6 -24, 7 -30 dB. Consequence: on the BK4819 a Tone1 level depends on [REG_2C](reg-2C.md) and [REG_2F](reg-2F.md). On the BK4829 [REG_2F&lt;11:9&gt;](reg-2F.md#field-bk4819-2F-0-3) is an RX gain (see the [REG_2F](reg-2F.md) 13:12, [REG_2F&lt;11:9&gt;](reg-2F.md#field-bk4819-2F-0-3) field); no effect on Tone1 in TX.

<a id="field-bk4819-2F-0-4"></a>
**Bits 8:6 · `RX_AF_ATTEN` — RX AF attenuator**

RX audio attenuator, 6 dB per step, flat across the band; the firmware value is code 2 (baseline). Relative to 2: 0 +11.4, 1 +5.9, 3 -6.1, 4 -11.9, 5 -18.1, 6 -24.8, 7 -41.6 dB. Bit 7 belongs to this field (toggling it gives code 0). 7 is part of the RX attenuator [REG_2F&lt;8:6&gt;](reg-2F.md#field-bk4819-2F-0-4).

<a id="field-bk4819-2F-0-5"></a>
**Bits 5 · `UNDOCUMENTED5` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2F-0-7"></a>
**Bits 3:0 · `UNDOCUMENTED3_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2E](reg-2E.md) · [Next: REG_30](reg-30.md)
