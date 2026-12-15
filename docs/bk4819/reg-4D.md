# REG_4D — Squelch: glitch threshold to open

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-4D.md) · [Differences](../differences.md)

**Reset:** `0xA020`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | `DELAYS` | `rw` / `rw` | `0b10100000`<br>`0xA0` | Other bits per the doc (delays); not measured. |
| `7:0`<br>`0x00FF` | [`GLITCH_OPEN`](#field-bk4819-4D-0-1) | `rw` / `rw` | `0b00100000`<br>`0x20` | [REG_4D&lt;7:0&gt;](reg-4D.md#field-bk4819-4D-0-1) = glitch threshold to OPEN; the squelch can open when [REG_63](reg-63.md) <= this value. |

<a id="field-bk4819-4D-0-1"></a>
**Bits 7:0 · `GLITCH_OPEN` — Glitch threshold to open**

[REG_4D&lt;7:0&gt;](reg-4D.md#field-bk4819-4D-0-1) = glitch threshold to OPEN: the squelch can open when [REG_63](reg-63.md) <= this value. The Beken list labels it 'squelch = 0' (swapped)

---

[Previous: REG_4C](reg-4C.md) · [Next: REG_4E](reg-4E.md)
