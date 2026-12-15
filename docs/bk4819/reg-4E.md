# REG_4E — Squelch: glitch threshold to close, delays

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-4E.md) · [Differences](../differences.md)

**Reset:** `0x6F08`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`UNDOCUMENTED15_14`](#field-bk4819-4E-0-0) | `rw` / `rw` | `0b01`<br>`0x1` | No function described; reset 0b01. |
| `13:11`<br>`0x3800` | [`OPEN_DELAY`](#field-bk4819-4E-0-1) | `rw` / `rw` | `0b101`<br>`0x5` | [REG_4E&lt;13:11&gt;](reg-4E.md#field-bk4819-4E-0-1) open delay: 0-3 within about 40 ms, 4-7 about 90 ms. |
| `10:9`<br>`0x0600` | `CLOSE_DELAY` | `rw` / `rw` | `0b11`<br>`0x3` | [REG_4E&lt;10:9&gt;](reg-4E.md) close delay: 0 immediate, 1-2 up to about 90 ms, 3 up to about 140 ms. |
| `8`<br>`0x0100` | [`UNDOCUMENTED8`](#field-bk4819-4E-0-3) | `rw` / `rw` | `0b1`<br>`0x1` | No function described; reset 0. |
| `7:0`<br>`0x00FF` | [`GLITCH_CLOSE`](#field-bk4819-4E-0-4) | `rw` / `rw` | `0b00001000`<br>`0x08` | [REG_4E&lt;7:0&gt;](reg-4E.md#field-bk4819-4E-0-4) = glitch threshold to CLOSE; the squelch closes when [REG_63](reg-63.md) > this value. |

<a id="field-bk4819-4E-0-0"></a>
**Bits 15:14 · `UNDOCUMENTED15_14` — Undocumented**

No function described; reset 0b01. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-4E-0-1"></a>
**Bits 13:11 · `OPEN_DELAY` — Open delay**

[REG_4E&lt;13:11&gt;](reg-4E.md#field-bk4819-4E-0-1) open delay: 0-3 within about 40 ms, 4-7 about 90 ms

<a id="field-bk4819-4E-0-3"></a>
**Bits 8 · `UNDOCUMENTED8` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-4E-0-4"></a>
**Bits 7:0 · `GLITCH_CLOSE` — Glitch threshold to close**

[REG_4E&lt;7:0&gt;](reg-4E.md#field-bk4819-4E-0-4) = glitch threshold to CLOSE: the squelch closes when [REG_63](reg-63.md) > this value (the doc's label is swapped)

---

[Previous: REG_4D](reg-4D.md) · [Next: REG_4F](reg-4F.md)
