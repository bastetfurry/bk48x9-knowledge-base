# REG_4B — Mic gain, ALC, weak-signal filter switch

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-4B.md) · [Differences](../differences.md)

**Reset:** `0x710D`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | `UNDOCUMENTED15_13` | `rw` / `rw` | `0b011`<br>`0x3` | Reset value of [REG_4B&lt;15:8&gt;](reg-4B.md) is 71 (two resets). |
| `12`<br>`0x1000` | [`WEAK_SWITCH_EN`](#field-bk4829-4B-1-1) | `rw` / `rw` | `0b1`<br>`0x1` | Clearing it keeps the steady state on [REG_43&lt;14:12&gt;](reg-43.md#field-bk4829-43-1-1) but not the 40 ms restart window. |
| `11:8`<br>`0x0F00` | [`WEAK_THRESHOLD`](#field-bk4829-4B-1-2) | `rw` / `rw` | `0b0001`<br>`0x1` | Level-driven threshold as on the BK4819; step 15 toggles the filters. |
| `7:6`<br>`0x00C0` | [`UNDOCUMENTED7_6`](#field-bk4829-4B-1-3) | `rw` / `rw` | `0b00`<br>`0x0` | No function described; reset 0x710D. |
| `5`<br>`0x0020` | [`ALC_DIS`](#field-bk4829-4B-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | Effect not measured on this chip; on the BK4819, 0 adds 4 to the mic gain index. |
| `4:0`<br>`0x001F` | [`MIC_GAIN_INDEX`](#field-bk4829-4B-1-5) | `rw` / `rw` | `0b01101`<br>`0x0D` | Mic gain index; holds all bits and reads back as written in RX; gain per step not measured. |

<a id="field-bk4829-4B-1-1"></a>
**Bits 12 · `WEAK_SWITCH_EN` — Weak-signal filter switch enable**

Clearing it keeps the steady state on [REG_43&lt;14:12&gt;](reg-43.md#field-bk4829-43-1-1) but does not remove the 40 ms weak-filter window after a restart.

<a id="field-bk4829-4B-1-2"></a>
**Bits 11:8 · `WEAK_THRESHOLD` — Weak-signal RSSI threshold**

Level-driven threshold as on the BK4819. At step 15 with a carrier between the two filter widths the chip toggles between the filters every 30-50 ms. The firmware's step 1 never selects the weak filter at RSSI >= 158.

<a id="field-bk4829-4B-1-3"></a>
**Bits 7:6 · `UNDOCUMENTED7_6` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-4B-1-4"></a>
**Bits 5 · `ALC_DIS` — ALC disable**

Not measured on the BK4829: its mic path could not be measured on the UV-K1 bench. The bit holds writes. Unlike the BK4819, [REG_4B&lt;4:0&gt;](reg-4B.md#field-bk4829-4B-1-5) reads back as written here, so the +4 offset that [REG_4B&lt;5&gt;](reg-4B.md#field-bk4829-4B-1-4) = 0 gives on the BK4819 is not visible in a read. On the BK4819, 0 (reset) makes the effective mic gain index [REG_4B&lt;4:0&gt;](reg-4B.md#field-bk4829-4B-1-5) + 4 and 1 uses the written value.

<a id="field-bk4829-4B-1-5"></a>
**Bits 4:0 · `MIC_GAIN_INDEX` — TX mic gain index**

Holds all bits; reads back as written in RX (no +4 offset). Gain per step not measured on the BK4829.

---

[Previous: REG_4A](reg-4A.md) · [Next: REG_4C](reg-4C.md)
