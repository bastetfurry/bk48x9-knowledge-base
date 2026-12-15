# REG_4B — Mic gain, ALC, weak-signal filter switch

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-4B.md) · [Differences](../differences.md)

**Reset:** `0x7100`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`UNDOCUMENTED15_13`](#field-bk4819-4B-0-0) | `rw` / `rw` | `0b011`<br>`0x3` | Reset value of [REG_4B&lt;15:8&gt;](reg-4B.md) is 71; no firmware writes [REG_4B&lt;15:13&gt;](reg-4B.md#field-bk4819-4B-0-0). |
| `12`<br>`0x1000` | [`WEAK_SWITCH_EN`](#field-bk4819-4B-0-1) | `rw` / `rw` | `0b1`<br>`0x1` | 1 = use [REG_43&lt;11:9&gt;](reg-43.md#field-bk4819-43-0-2) while [REG_67](reg-67.md) is below the [REG_4B&lt;11:8&gt;](reg-4B.md#field-bk4819-4B-0-2) threshold; 0 = never. |
| `11:8`<br>`0x0F00` | [`WEAK_THRESHOLD`](#field-bk4819-4B-0-2) | `rw` / `rw` | `0b0001`<br>`0x1` | Weak-signal RSSI threshold, about 8.5 RSSI counts (4 dB) per step. |
| `7:6`<br>`0x00C0` | [`UNDOCUMENTED7_6`](#field-bk4819-4B-0-3) | `rw` / `rw` | `0b00`<br>`0x0` | No function described; reset 0x7100. |
| `5`<br>`0x0020` | [`ALC_DIS`](#field-bk4819-4B-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | 0 adds +4 to the mic gain index; 1 uses the written value. |
| `4:0`<br>`0x001F` | [`MIC_GAIN_INDEX`](#field-bk4819-4B-0-5) | `rw` / `rw` | `0b00000`<br>`0x00` | Mic gain index, about 1.0 dB per step; RX reads 0. |

<a id="field-bk4819-4B-0-0"></a>
**Bits 15:13 · `UNDOCUMENTED15_13` — Undocumented (three values tested, no difference)**

Reset value of [REG_4B&lt;15:8&gt;](reg-4B.md) is 71 (two resets). No firmware writes [REG_4B&lt;15:13&gt;](reg-4B.md#field-bk4819-4B-0-0). Values 0x50/0x70/0x90 of [REG_4B&lt;15:8&gt;](reg-4B.md) behave alike.

<a id="field-bk4819-4B-0-1"></a>
**Bits 12 · `WEAK_SWITCH_EN` — Weak-signal filter switch enable**

1 = use [REG_43&lt;11:9&gt;](reg-43.md#field-bk4819-43-0-2) while the in-channel RSSI ([REG_67](reg-67.md)) is below the [REG_4B&lt;11:8&gt;](reg-4B.md#field-bk4819-4B-0-2) threshold; 0 = never. It follows the RSSI, not the signal: an adjacent-channel signal stops it only if it lifts [REG_67](reg-67.md).

<a id="field-bk4819-4B-0-2"></a>
**Bits 11:8 · `WEAK_THRESHOLD` — Weak-signal RSSI threshold**

RSSI threshold for the weak-signal switch, about 8.5 RSSI counts (4 dB) per step: step 1 about 125, 10-11 about 202, 13-14 about 223, 15 about 245. The firmware's step 1 is below any usable signal, so the weak filter is never used.

<a id="field-bk4819-4B-0-3"></a>
**Bits 7:6 · `UNDOCUMENTED7_6` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-4B-0-4"></a>
**Bits 5 · `ALC_DIS` — ALC disable**

0 (reset): the effective mic gain index is [REG_4B&lt;4:0&gt;](reg-4B.md#field-bk4819-4B-0-5) + 4 (about +4 dB), at every level. 1: index = written value. No adaptive ALC action seen in 1.5 s key-ups; the TX clips at about 2.0-2.3 kHz deviation either way.

<a id="field-bk4819-4B-0-5"></a>
**Bits 4:0 · `MIC_GAIN_INDEX` — TX mic gain index**

Mic gain index, about 1.0 dB per step. With [REG_4B&lt;5&gt;](reg-4B.md#field-bk4819-4B-0-4) = 0 the effective (and in-TX read) index is (written + 4) mod 32, so 28-31 wrap to the bottom. RX reads 0. Kept until a reset; the firmware does not write it in TX.

---

[Previous: REG_4A](reg-4A.md) · [Next: REG_4C](reg-4C.md)
