# REG_6B — In-band audio meter (undocumented)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-6B.md) · [Differences](../differences.md)

**Reset:** `0x1612`

**Notes**

In-band audio meter, both bytes alike: about 20 on noise, about 8 with a 1 kHz tone at about 1.5 kHz deviation, 3 with a 3 kHz tone (out of band).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`INBAND_LEVEL_15_8`](#field-bk4819-6B-0-0) | `status` / `ignored` | `0b00010110`<br>`0x16` | In-band audio meter; about 20 on noise. |
| `7:0`<br>`0x00FF` | [`INBAND_LEVEL_7_0`](#field-bk4819-6B-0-1) | `status` / `ignored` | `0b00010010`<br>`0x12` | In-band audio meter; about 20 on noise. |

<a id="field-bk4819-6B-0-0"></a>
**Bits 15:8 · `INBAND_LEVEL_15_8` — In-band audio meter, high byte**

In-band audio meter; about 20 on noise. Conditions: see the layout notes.

<a id="field-bk4819-6B-0-1"></a>
**Bits 7:0 · `INBAND_LEVEL_7_0` — In-band audio meter, low byte**

In-band audio meter; about 20 on noise. Conditions: see the layout notes.

---

[Previous: REG_6A](reg-6A.md) · [Next: REG_6C](reg-6C.md)
