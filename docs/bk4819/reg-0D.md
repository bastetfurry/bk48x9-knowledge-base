# REG_0D — Frequency scan busy flag and result, high 11 bits

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-0D.md) · [Differences](../differences.md)

**Reset:** `0x8000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`SCAN_BUSY`](#field-bk4819-0D-0-0) | `status` / `ignored` | `0b1`<br>`0x1` | Scan busy. |
| `14:11`<br>`0x7800` | [`CONSTANT14_11`](#field-bk4819-0D-0-1) | `zero` / `ignored` | `0b0000`<br>`0x0` | No function described; reset 0x8000. |
| `10:0`<br>`0x07FF` | [`SCAN_FREQ_HIGH`](#field-bk4819-0D-0-2) | `status` / `ignored` | `0b00000000000`<br>`0x000` | Frequency found, high 11 bits (10 Hz units). |

<a id="field-bk4819-0D-0-0"></a>
**Bits 15 · `SCAN_BUSY` — Scan busy**

[REG_0D&lt;15&gt;](reg-0D.md#field-bk4819-0D-0-0) = scan busy.

<a id="field-bk4819-0D-0-1"></a>
**Bits 14:11 · `CONSTANT14_11` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-0D-0-2"></a>
**Bits 10:0 · `SCAN_FREQ_HIGH` — Scan frequency, high 11 bits**

Frequency found = [REG_0D&lt;10:0&gt;](reg-0D.md#field-bk4819-0D-0-2) × 65536 + [REG_0E&lt;15:0&gt;](reg-0E.md#field-bk4819-0E-0-0), in 10 Hz units (Beken doc). Scan control is in [REG_32](reg-32.md).

---

[Previous: REG_0C](reg-0C.md) · [Next: REG_0E](reg-0E.md)
