# REG_32 — Frequency scan control

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-32.md) · [Differences](../differences.md)

**Reset:** `0x0244`

**Notes**

Beken doc: [REG_32&lt;15:14&gt;](reg-32.md#field-bk4819-32-0-0) scan time (0.2 / 0.4 / 0.8 / 1.6 s), 0 = scan enable; result in [REG_0D](reg-0D.md)/[REG_0E](reg-0E.md). All 16 bits read-back; power-up 0x0244.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`SCAN_TIME`](#field-bk4819-32-0-0) | `rw` / `rw` | `0b00`<br>`0x0` | Scan time: 0.2 / 0.4 / 0.8 / 1.6 s. |
| `13:1`<br>`0x3FFE` | [`UNDOCUMENTED13_1`](#field-bk4819-32-0-1) | `rw` / `rw` | `0b0000100100010`<br>`0x0122` | No function described; read-back works. |
| `0`<br>`0x0001` | [`SCAN_ENABLE`](#field-bk4819-32-0-2) | `rw` / `rw` | `0b0`<br>`0x0` | Scan enable (bit 0). |

<a id="field-bk4819-32-0-0"></a>
**Bits 15:14 · `SCAN_TIME` — Scan time**

Scan time (bits 15:14): 0.2 / 0.4 / 0.8 / 1.6 s.

<a id="field-bk4819-32-0-1"></a>
**Bits 13:1 · `UNDOCUMENTED13_1` — Undocumented**

No function described; all bits read-back.

<a id="field-bk4819-32-0-2"></a>
**Bits 0 · `SCAN_ENABLE` — Scan enable**

Documented as scan enable; result in [REG_0D](reg-0D.md)/[REG_0E](reg-0E.md).

---

[Previous: REG_31](reg-31.md) · [Next: REG_33](reg-33.md)
