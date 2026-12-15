# REG_62 — Level readouts (undocumented)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-62.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`LEVEL_AFTER_GAIN`](#field-bk4819-62-0-0) | `status` / `ignored` | `0b00000000`<br>`0x00` | Level after all gain stages; about 1 count per dB. |
| `7:0`<br>`0x00FF` | [`LEVEL_BEFORE_GAIN`](#field-bk4819-62-0-1) | `status` / `ignored` | `0b00000000`<br>`0x00` | Level before the gain stages; moves with [REG_13&lt;9:8&gt;](reg-13.md#field-bk4819-13-0-1). |

<a id="field-bk4819-62-0-0"></a>
**Bits 15:8 · `LEVEL_AFTER_GAIN` — Level after gain stages**

[REG_62&lt;15:8&gt;](reg-62.md#field-bk4819-62-0-0) = level after all gain stages (about 1 count per dB); On the UV-K5 V1 with auto AGC both bytes scatter and do not rise steadily with the signal ([REG_62&lt;15:8&gt;](reg-62.md#field-bk4819-62-0-0) 64-66 with no signal, 55-78 with carriers at RSSI 231-296).

<a id="field-bk4819-62-0-1"></a>
**Bits 7:0 · `LEVEL_BEFORE_GAIN` — Level before gain stages**

[REG_62&lt;7:0&gt;](reg-62.md#field-bk4819-62-0-1) = level before them (moves only with the LNA-short field [REG_13&lt;9:8&gt;](reg-13.md#field-bk4819-13-0-1)) (RT-890, early run). On the UV-K5 V1 with auto AGC both bytes scatter and do not rise steadily with the signal ([REG_62&lt;15:8&gt;](reg-62.md#field-bk4819-62-0-0) 64-66 with no signal, 55-78 with carriers at RSSI 231-296).

---

[Previous: REG_61](reg-61.md) · [Next: REG_63](reg-63.md)
