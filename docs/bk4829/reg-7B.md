# REG_7B — RSSI correction table

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-7B.md) · [Differences](../differences.md)

**Reset:** `0xAE34`

**Notes**

Three 5-bit RSSI corrections in [REG_7B&lt;15:11&gt;](reg-7B.md#field-bk4829-7B-1-0), [REG_7B&lt;10:6&gt;](reg-7B.md#field-bk4829-7B-1-1) and [REG_7B&lt;5:1&gt;](reg-7B.md#field-bk4829-7B-1-2), same layout as the BK4819, about 1.96 counts per LSB; bit 0 is unused. The firmware sets the three stages near mid-scale.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:11`<br>`0xF800` | [`RSSI_CORR_15_11`](#field-bk4829-7B-1-0) | `rw` / `rw` | `0b10101`<br>`0x15` | RSSI correction stage, about 1.96 counts per LSB. |
| `10:6`<br>`0x07C0` | [`RSSI_CORR_10_6`](#field-bk4829-7B-1-1) | `rw` / `rw` | `0b11000`<br>`0x18` | RSSI correction stage, about 1.96 counts per LSB. |
| `5:1`<br>`0x003E` | [`RSSI_CORR_5_1`](#field-bk4829-7B-1-2) | `rw` / `rw` | `0b11010`<br>`0x1A` | RSSI correction stage, about 1.96 counts per LSB. |
| `0`<br>`0x0001` | [`UNDOCUMENTED0`](#field-bk4829-7B-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | Unused bit 0. |

<a id="field-bk4829-7B-1-0"></a>
**Bits 15:11 · `RSSI_CORR_15_11` — RSSI correction 15:11**

One of three 5-bit RSSI correction stages in bits 15:11.

<a id="field-bk4829-7B-1-1"></a>
**Bits 10:6 · `RSSI_CORR_10_6` — RSSI correction 10:6**

One of three 5-bit RSSI correction stages in bits 10:6.

<a id="field-bk4829-7B-1-2"></a>
**Bits 5:1 · `RSSI_CORR_5_1` — RSSI correction 5:1**

One of three 5-bit RSSI correction stages in bits 5:1.

<a id="field-bk4829-7B-1-3"></a>
**Bits 0 · `UNDOCUMENTED0` — Undocumented**

Unused bit 0; not part of the three 5-bit correction stages.

---

[Previous: REG_7A](reg-7A.md) · [Next: REG_7C](reg-7C.md)
