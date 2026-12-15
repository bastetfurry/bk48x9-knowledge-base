# REG_66 — Undocumented level readout

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-66.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Two matching level bytes that compress with level: about 0x46 with no signal, about 20 at RSSI ~231, about 10 at 283-296; a 3 kHz tone reads like 1 kHz.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`HB_LEVEL_15_8`](#field-bk4819-66-0-0) | `status` / `ignored` | `0b00000000`<br>`0x00` | High-band level; compresses with level. |
| `7:0`<br>`0x00FF` | [`HB_LEVEL_7_0`](#field-bk4819-66-0-1) | `status` / `ignored` | `0b00000000`<br>`0x00` | High-band level; compresses with level. |

<a id="field-bk4819-66-0-0"></a>
**Bits 15:8 · `HB_LEVEL_15_8` — High-band level, high byte**

High-band level; compresses with level. Conditions: see the layout notes.

<a id="field-bk4819-66-0-1"></a>
**Bits 7:0 · `HB_LEVEL_7_0` — High-band level, low byte**

High-band level; compresses with level. Conditions: see the layout notes.

---

[Previous: REG_65](reg-65.md) · [Next: REG_67](reg-67.md)
