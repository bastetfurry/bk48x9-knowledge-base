# REG_65 — Ex-noise

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-65.md) · [Differences](../differences.md)

**Reset:** `0xFF7F`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`UNDOCUMENTED15_12`](#field-bk4819-65-0-0) | `ro` / `ignored` | `0b1111`<br>`0xF` | No function described; reset 0xFF7F. |
| `11`<br>`0x0800` | [`CONSTANT11`](#field-bk4819-65-0-1) | `one` / `ignored` | `0b1`<br>`0x1` | No function described; reset 0xFF7F. |
| `10:9`<br>`0x0600` | [`UNDOCUMENTED10_9`](#field-bk4819-65-0-2) | `ro` / `ignored` | `0b11`<br>`0x3` | No function described; reset 0xFF7F. |
| `8`<br>`0x0100` | [`CONSTANT8`](#field-bk4819-65-0-3) | `one` / `ignored` | `0b1`<br>`0x1` | No function described; reset 0xFF7F. |
| `7:0`<br>`0x00FF` | [`EX_NOISE`](#field-bk4819-65-0-4) | `status` / `ignored` | `0b01111111`<br>`0x7F` | Ex-noise; falls with signal, higher with a 3 kHz tone. |

<a id="field-bk4819-65-0-0"></a>
**Bits 15:12 · `UNDOCUMENTED15_12` — Undocumented status**

The read-back matrix lists the bits as read-only status.

<a id="field-bk4819-65-0-1"></a>
**Bits 11 · `CONSTANT11` — Constant**

The bits always read 1 in the read-back matrix.

<a id="field-bk4819-65-0-2"></a>
**Bits 10:9 · `UNDOCUMENTED10_9` — Undocumented status**

The read-back matrix lists the bits as read-only status.

<a id="field-bk4819-65-0-3"></a>
**Bits 8 · `CONSTANT8` — Constant**

The bits always read 1 in the read-back matrix.

<a id="field-bk4819-65-0-4"></a>
**Bits 7:0 · `EX_NOISE` — Ex-noise**

65 ex-noise; 65 ([REG_65&lt;7:0&gt;](reg-65.md#field-bk4819-65-0-4); [REG_65&lt;15:8&gt;](reg-65.md) read 0) falls from about 78 with no signal to about 20 at RSSI ~231 and 17 at a strong carrier, is higher with a 3 kHz tone (about 40), stays about 17 up to 2.7 kHz deviation in narrow mode and jumps to 57-64 at 3.7 kHz (over-deviation); in wide mode 9-17.

---

[Previous: REG_64](reg-64.md) · [Next: REG_66](reg-66.md)
