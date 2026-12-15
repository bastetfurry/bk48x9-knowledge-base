# REG_2A — Undocumented (AM front end)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-2A.md) · [Differences](../differences.md)

**Reset:** `0x4711`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4819-2A-0-0) | `rw` / `rw` | `0b0100011100010001`<br>`0x4711` | No effect of any value in FM (audio, raw taps, FSK); AM not tested. |

<a id="field-bk4819-2A-0-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented (no effect in FM; AM untested)**

No effect of any value in FM (audio, raw taps, FSK). The firmware's AM values are not tested in AM. The neighbouring [REG_42&lt;15&gt;](reg-42.md#field-bk4819-42-0-0) does change the FM demodulator output (see [REG_42](reg-42.md)).

---

[Previous: REG_29](reg-29.md) · [Next: REG_2B](reg-2B.md)
