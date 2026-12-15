# REG_2A — Undocumented (AM front end)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-2A.md) · [Differences](../differences.md)

**Reset:** `0x5109`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4829-2A-1-0) | `rw` / `rw` | `0b0101000100001001`<br>`0x5109` | Firmware sets AM values here (VHF and UHF separately); no effect in FM with a signal; AM not tested. |

<a id="field-bk4829-2A-1-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented (no effect in FM; AM untested)**

Firmware sets AM values in [REG_2A](reg-2A.md) and [REG_42](reg-42.md), separately for VHF and UHF. In FM no value of [REG_2A](reg-2A.md) or [REG_42](reg-42.md) (including [REG_42&lt;15&gt;](reg-42.md#field-bk4829-42-1-0)) has an effect with a signal.

---

[Previous: REG_29](reg-29.md) · [Next: REG_2B](reg-2B.md)
