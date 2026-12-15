# REG_1C — Undocumented (BK4829 front end)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-1C.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`FRONT_END`](#field-bk4829-1C-1-0) | `rw` / `rw` | `0b0000000000000000`<br>`0x0000` | Undocumented front end; all bits hold writes; keep the firmware's setting. |

<a id="field-bk4829-1C-1-0"></a>
**Bits 15:0 · `FRONT_END` — Undocumented front end**

All bits hold writes; the firmware initialises it. Clearing bit 9 or 10 can deafen the receiver, depending on where the signal sits in the passband: with the AFC off, 9 cleared deafens at passband offsets 0 and -750 Hz, 10 cleared at -1500 Hz, neither at +750 Hz. Bit 1 lowers RSSI by about 7. Keep the firmware's setting.

---

[Previous: REG_1B](reg-1B.md) · [Next: REG_1D](reg-1D.md)
