# REG_62 — Level readouts (undocumented)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-62.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Two level bytes, rising with the signal under auto AGC: [REG_62&lt;15:8&gt;](reg-62.md#field-bk4829-62-1-0) / [REG_62&lt;7:0&gt;](reg-62.md#field-bk4829-62-1-1) = 51/63 with no signal, 68/63 at RSSI 193, 73/69 at 259, 80/80 at 302 (saturated).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`LEVEL_AFTER_GAIN`](#field-bk4829-62-1-0) | `status` / `ignored` | `0b00000000`<br>`0x00` | Level after gain stages; rises with the signal. |
| `7:0`<br>`0x00FF` | [`LEVEL_BEFORE_GAIN`](#field-bk4829-62-1-1) | `status` / `ignored` | `0b00000000`<br>`0x00` | Level before gain stages; rises with the signal. |

<a id="field-bk4829-62-1-0"></a>
**Bits 15:8 · `LEVEL_AFTER_GAIN` — Level after gain stages**

Level after gain stages; rises with the signal. Conditions: see the layout notes.

<a id="field-bk4829-62-1-1"></a>
**Bits 7:0 · `LEVEL_BEFORE_GAIN` — Level before gain stages**

Level before gain stages; rises with the signal. Conditions: see the layout notes.

---

[Previous: REG_61](reg-61.md) · [Next: REG_63](reg-63.md)
