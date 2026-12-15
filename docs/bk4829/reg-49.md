# REG_49 — RF AGC thresholds

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-49.md) · [Differences](../differences.md)

**Reset:** `0x2830`

**Notes**

AGC_UPPER, AGC_LOWER: [REG_49&lt;6:0&gt;](reg-49.md#field-bk4829-49-1-2) = lower threshold: raising it adds gain (with a strong carrier and [REG_49&lt;13:7&gt;](reg-49.md#field-bk4829-49-1-1) = 127 the index went 0, 1, 3 at 80 and 100).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`LO_SELECT`](#field-bk4829-49-1-0) | `rw` / `rw` | `0b00`<br>`0x0` | LO select; not tested. |
| `13:7`<br>`0x3F80` | [`AGC_UPPER`](#field-bk4829-49-1-1) | `rw` / `rw` | `0b1010000`<br>`0x50` | RF AGC upper threshold; lowering it removes gain. |
| `6:0`<br>`0x007F` | [`AGC_LOWER`](#field-bk4829-49-1-2) | `rw` / `rw` | `0b0110000`<br>`0x30` | RF AGC lower threshold; raising it adds gain; with [REG_49&lt;6:0&gt;](reg-49.md#field-bk4829-49-1-2) = 0 gain never rises again. |

<a id="field-bk4829-49-1-0"></a>
**Bits 15:14 · `LO_SELECT` — LO select**

[REG_49&lt;15:14&gt;](reg-49.md#field-bk4829-49-1-0) not tested.

<a id="field-bk4829-49-1-1"></a>
**Bits 13:7 · `AGC_UPPER` — RF AGC upper threshold**

[REG_49&lt;13:7&gt;](reg-49.md#field-bk4829-49-1-1) = upper threshold: lowering it removes gain (in the dark the index went 3, 2, 1, 0, 5 as it went 50, 30, 20, 10). With [REG_49&lt;6:0&gt;](reg-49.md#field-bk4829-49-1-2) = 0 the gain never rises again, so the state depends on the history. Conditions: see the layout notes.

<a id="field-bk4829-49-1-2"></a>
**Bits 6:0 · `AGC_LOWER` — RF AGC lower threshold**

With [REG_49&lt;6:0&gt;](reg-49.md#field-bk4829-49-1-2) = 0 the gain never rises again, so the state depends on the history Conditions: see the layout notes.

---

[Previous: REG_48](reg-48.md) · [Next: REG_4A](reg-4A.md)
