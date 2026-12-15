# REG_42 — Undocumented (demodulator, AM)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-42.md) · [Differences](../differences.md)

**Reset:** `0x6B5A`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4829-42-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | No effect in FM with a signal (on the BK4819 this bit changes the FM demodulator output); AM not tested. |
| `14:0`<br>`0x7FFF` | [`UNDOCUMENTED14_0`](#field-bk4829-42-1-1) | `rw` / `rw` | `0b110101101011010`<br>`0x6B5A` | No effect in FM with a signal; AM not tested. |

<a id="field-bk4829-42-1-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented (no effect in FM)**

In FM no value of [REG_2A](reg-2A.md) or [REG_42](reg-42.md) (including [REG_42&lt;15&gt;](reg-42.md#field-bk4829-42-1-0)) has an effect with a signal.

<a id="field-bk4829-42-1-1"></a>
**Bits 14:0 · `UNDOCUMENTED14_0` — Undocumented (no effect in FM)**

In FM no value of [REG_2A](reg-2A.md) or [REG_42](reg-42.md) (including [REG_42&lt;15&gt;](reg-42.md#field-bk4829-42-1-0)) has an effect with a signal.

---

[Previous: REG_41](reg-41.md) · [Next: REG_43](reg-43.md)
