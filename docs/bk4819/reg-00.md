# REG_00 — Soft reset and chip ID

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-00.md) · [Differences](../differences.md)

**Reset:** `0x4819`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`SOFT_RESET`](#field-bk4819-00-0-0) | `zero` / `rw` | `0b0`<br>`0x0` | Write 1 to reset the chip; the host must re-initialise it. |
| `14:0`<br>`0x7FFF` | `CHIP_ID` | `ro` / `ignored` | `0b100100000011001`<br>`0x4819` | Reads 0x4819. |

<a id="field-bk4819-00-0-0"></a>
**Bits 15 · `SOFT_RESET` — Soft reset**

Write 1 to reset the chip; all registers return to their power-up values (the reset column of the overview); two resets gave the same values in every register that is not live status. The host must re-initialise the chip afterwards.

---

[Next: REG_01](reg-01.md)
