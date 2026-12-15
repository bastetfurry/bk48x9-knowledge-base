# REG_66 — Undocumented level readout

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-66.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Two bytes, highest with noise: [REG_66&lt;15:8&gt;](reg-66.md#field-bk4829-66-1-0) / [REG_66&lt;7:0&gt;](reg-66.md#field-bk4829-66-1-1) = 45/33 with no signal and at RSSI 193, 21/7 at 259, 47/15 at 302 (not monotonic). At a strong signal a small 3 kHz tone (about 0.2 kHz deviation) reads like a 1 kHz one; larger tones not measured.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`HB_LEVEL_15_8`](#field-bk4829-66-1-0) | `status` / `ignored` | `0b00000000`<br>`0x00` | High-band level; highest with noise. |
| `7:0`<br>`0x00FF` | [`HB_LEVEL_7_0`](#field-bk4829-66-1-1) | `status` / `ignored` | `0b00000000`<br>`0x00` | High-band level; highest with noise. |

<a id="field-bk4829-66-1-0"></a>
**Bits 15:8 · `HB_LEVEL_15_8` — High-band level, high byte**

Function unknown. Conditions: see the layout notes.

<a id="field-bk4829-66-1-1"></a>
**Bits 7:0 · `HB_LEVEL_7_0` — High-band level, low byte**

Function unknown. Conditions: see the layout notes.

---

[Previous: REG_65](reg-65.md) · [Next: REG_67](reg-67.md)
