# REG_17 — Undocumented (BK4829 TX path bit 0; BK4819 reads 0)

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-17.md) · [Differences](../differences.md)

**Reset:** `0x7839`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:1`<br>`0xFFFE` | [`UNDOCUMENTED15_1`](#field-bk4829-17-1-0) | `rw` / `rw` | `0b011110000011100`<br>`0x3C1C` | No function described; reset 0x7839. |
| `0`<br>`0x0001` | [`TX_PATH_17`](#field-bk4829-17-1-1) | `rw` / `rw` | `0b1`<br>`0x1` | TX path bit; 0 leaves no carrier within 100 kHz. |

<a id="field-bk4829-17-1-0"></a>
**Bits 15:1 · `UNDOCUMENTED15_1` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-17-1-1"></a>
**Bits 0 · `TX_PATH_17` — TX path**

[REG_17&lt;0&gt;](reg-17.md#field-bk4829-17-1-1) = 0 leaves no carrier within 100 kHz in TX (from 0x7839). [REG_1B&lt;11&gt;](reg-1B.md#field-bk4829-1B-1-4) = 1: no TX effect (from 0x43E8). The two chips differ here. [REG_17](reg-17.md) holds all 16 bits.

---

[Previous: REG_16](reg-16.md) · [Next: REG_18](reg-18.md)
