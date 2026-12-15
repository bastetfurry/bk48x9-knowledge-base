# REG_6B — In-band audio meter (undocumented)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-6B.md) · [Differences](../differences.md)

**Reset:** `0x1015`

**Notes**

In-band audio level, both bytes alike: about 21 on noise, 3 with a carrier carrying no tone or only a small one (about 0.2 kHz deviation, 1 or 3 kHz); an early run read 17 at 1 kHz full deviation (not repeated).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`INBAND_LEVEL_15_8`](#field-bk4829-6B-1-0) | `status` / `ignored` | `0b00010000`<br>`0x10` | In-band audio level; about 21 on noise. |
| `7:0`<br>`0x00FF` | [`INBAND_LEVEL_7_0`](#field-bk4829-6B-1-1) | `status` / `ignored` | `0b00010101`<br>`0x15` | In-band audio level; about 21 on noise. |

<a id="field-bk4829-6B-1-0"></a>
**Bits 15:8 · `INBAND_LEVEL_15_8` — In-band audio meter, high byte**

In-band audio level; about 21 on noise. Conditions: see the layout notes.

<a id="field-bk4829-6B-1-1"></a>
**Bits 7:0 · `INBAND_LEVEL_7_0` — In-band audio meter, low byte**

In-band audio level; about 21 on noise. Conditions: see the layout notes.

---

[Previous: REG_6A](reg-6A.md) · [Next: REG_6C](reg-6C.md)
