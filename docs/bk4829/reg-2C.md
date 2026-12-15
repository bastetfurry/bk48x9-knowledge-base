# REG_2C — Undocumented (AF filters and gains)

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-2C.md) · [Differences](../differences.md)

**Reset:** `0x3462`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | `RX_LOW_CUT` | `rw` / `rw` | `0b00`<br>`0x0` | Relative to 00: 01 no change; 10 and 11 cut 400 Hz by about 7 dB and lift 2.5 kHz by 1.3 dB. |
| `13:12`<br>`0x3000` | [`UNDOCUMENTED13_12`](#field-bk4829-2C-1-1) | `rw` / `rw` | `0b11`<br>`0x3` | No function described; reset 0x3462. |
| `11:10`<br>`0x0C00` | [`TX_GAIN`](#field-bk4829-2C-1-2) | `rw` / `rw` | `0b01`<br>`0x1` | No effect on the tone or mic path. |
| `9:6`<br>`0x03C0` | [`UNDOCUMENTED9_6`](#field-bk4829-2C-1-3) | `rw` / `rw` | `0b0001`<br>`0x1` | No function described; reset 0x3462. |
| `5:2`<br>`0x003C` | [`TX_LF_LIFT`](#field-bk4829-2C-1-4) | `rw` / `rw` | `0b1000`<br>`0x8` | No effect on the tone or mic path. |
| `1:0`<br>`0x0003` | [`UNDOCUMENTED1_0`](#field-bk4829-2C-1-5) | `rw` / `rw` | `0b10`<br>`0x2` | No function described; reset 0x3462. |

<a id="field-bk4829-2C-1-1"></a>
**Bits 13:12 · `UNDOCUMENTED13_12` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2C-1-2"></a>
**Bits 11:10 · `TX_GAIN` — TX gain**

No effect on the tone or mic path (codes 0-3; the tones bypass it).

<a id="field-bk4829-2C-1-3"></a>
**Bits 9:6 · `UNDOCUMENTED9_6` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2C-1-4"></a>
**Bits 5:2 · `TX_LF_LIFT` — TX low-frequency lift**

No effect on the tone or mic path (codes 0/1/2/4/8; writes held in TX).

<a id="field-bk4829-2C-1-5"></a>
**Bits 1:0 · `UNDOCUMENTED1_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2B](reg-2B.md) · [Next: REG_2D](reg-2D.md)
