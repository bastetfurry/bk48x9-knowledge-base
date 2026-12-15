# REG_4E — Squelch: glitch threshold to close, delays

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-4E.md) · [Differences](../differences.md)

**Reset:** `0x6F08`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`UNDOCUMENTED15_14`](#field-bk4829-4E-1-0) | `rw` / `rw` | `0b01`<br>`0x1` | No function described; reset 0b01. |
| `13:11`<br>`0x3800` | [`OPEN_DELAY`](#field-bk4829-4E-1-1) | `rw` / `rw` | `0b101`<br>`0x5` | [REG_4E&lt;13:11&gt;](reg-4E.md#field-bk4829-4E-1-1) = open delay: 0, 2, 4, 7 gave 24, 29, 34, 39 ms. |
| `10:9`<br>`0x0600` | `CLOSE_DELAY` | `rw` / `rw` | `0b11`<br>`0x3` | [REG_4E&lt;10:9&gt;](reg-4E.md) = close delay: 0-3 gave 49, 59, 69, 79 ms (10 ms per step). |
| `8`<br>`0x0100` | [`UNDOCUMENTED8`](#field-bk4829-4E-1-3) | `rw` / `rw` | `0b1`<br>`0x1` | No function described; reset 0. |
| `7:0`<br>`0x00FF` | [`GLITCH_CLOSE`](#field-bk4829-4E-1-4) | `rw` / `rw` | `0b00001000`<br>`0x08` | [REG_4E&lt;7:0&gt;](reg-4E.md#field-bk4829-4E-1-4) = glitch threshold to close; closes when 63 > it. |

<a id="field-bk4829-4E-1-0"></a>
**Bits 15:14 · `UNDOCUMENTED15_14` — Undocumented**

No function described; reset 0b01. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-4E-1-1"></a>
**Bits 13:11 · `OPEN_DELAY` — Open delay**

[REG_4E&lt;13:11&gt;](reg-4E.md#field-bk4829-4E-1-1) = open delay: 0, 2, 4, 7 gave 24, 29, 34, 39 ms from the threshold write to [REG_0C&lt;1&gt;](reg-0C.md#field-bk4829-0C-1-12) = 1

<a id="field-bk4829-4E-1-3"></a>
**Bits 8 · `UNDOCUMENTED8` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-4E-1-4"></a>
**Bits 7:0 · `GLITCH_CLOSE` — Glitch threshold to close**

[REG_4E&lt;7:0&gt;](reg-4E.md#field-bk4829-4E-1-4) = glitch threshold to close: closes when 63 > it

---

[Previous: REG_4D](reg-4D.md) · [Next: REG_4F](reg-4F.md)
