# REG_73 — AFC control

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-73.md) · [Differences](../differences.md)

**Reset:** `0x4682`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`UNDOCUMENTED15_14`](#field-bk4829-73-1-0) | `rw` / `rw` | `0b01`<br>`0x1` | No function described; reset 0x4682. |
| `13:11`<br>`0x3800` | [`AFC_RANGE`](#field-bk4829-73-1-1) | `rw` / `rw` | `0b000`<br>`0x0` | AFC range; same ratio and settle behaviour as the BK4819. |
| `10:8`<br>`0x0700` | `AFC_RATE` | `rw` / `rw` | `0b110`<br>`0x6` | 0 acts as on the BK4819. |
| `7:5`<br>`0x00E0` | [`UNDOCUMENTED7_5`](#field-bk4829-73-1-3) | `rw` / `rw` | `0b100`<br>`0x4` | No function described; reset 0x4682. |
| `4`<br>`0x0010` | [`AFC_DIS`](#field-bk4829-73-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | 1 disables the AFC; firmware clears it for FM. |
| `3:1`<br>`0x000E` | [`UNDOCUMENTED3_1`](#field-bk4829-73-1-5) | `rw` / `rw` | `0b001`<br>`0x1` | No function described; reset 0x4682. |
| `0`<br>`0x0001` | `AFC_SETTLE` | `rw` / `rw` | `0b0`<br>`0x0` | 0 acts as on the BK4819. |

<a id="field-bk4829-73-1-0"></a>
**Bits 15:14 · `UNDOCUMENTED15_14` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-73-1-1"></a>
**Bits 13:11 · `AFC_RANGE` — AFC range**

4 = 1 disables the AFC. The firmware sets it at init and clears bit 4 for FM (0x4681, baseline): AFC on, and it re-centres an IF shift within 300 ms. 0 acts as on the BK4819.

<a id="field-bk4829-73-1-3"></a>
**Bits 7:5 · `UNDOCUMENTED7_5` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-73-1-4"></a>
**Bits 4 · `AFC_DIS` — AFC disable**

4 = 1 disables the AFC. The firmware sets it at init and clears bit 4 for FM (0x4681, baseline): AFC on, and it re-centres an IF shift within 300 ms.

<a id="field-bk4829-73-1-5"></a>
**Bits 3:1 · `UNDOCUMENTED3_1` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_72](reg-72.md) · [Next: REG_74](reg-74.md)
