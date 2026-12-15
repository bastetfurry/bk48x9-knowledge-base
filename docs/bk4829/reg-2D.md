# REG_2D — Undocumented (BK4829: RX attenuator)

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-2D.md) · [Differences](../differences.md)

**Reset:** `0x4B18`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`UNDOCUMENTED15_13`](#field-bk4829-2D-1-0) | `rw` / `rw` | `0b010`<br>`0x2` | No function described; reset 0x4B18. |
| `12:10`<br>`0x1C00` | [`RX_ATTEN`](#field-bk4829-2D-1-1) | `rw` / `rw` | `0b010`<br>`0x2` | RX audio attenuator, about 5.5 dB per step; default 010. |
| `9:0`<br>`0x03FF` | [`UNDOCUMENTED9_0`](#field-bk4829-2D-1-2) | `rw` / `rw` | `0b1100011000`<br>`0x318` | No function described; reset 0x4B18. |

<a id="field-bk4829-2D-1-0"></a>
**Bits 15:13 · `UNDOCUMENTED15_13` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2D-1-1"></a>
**Bits 12:10 · `RX_ATTEN` — RX attenuator**

RX audio attenuator, about 5.5 dB per step, default 010: 000 +11, 001 +5.8, 011 -5.3, 100 -10, 101 -14, 110 -20, 111 -35 dB.

<a id="field-bk4829-2D-1-2"></a>
**Bits 9:0 · `UNDOCUMENTED9_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2C](reg-2C.md) · [Next: REG_2E](reg-2E.md)
