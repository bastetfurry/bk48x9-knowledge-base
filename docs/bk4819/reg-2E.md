# REG_2E — CTCSS/CDCSS TX gain 2

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-2E.md) · [Differences](../differences.md)

**Reset:** `0x0204`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`UNDOCUMENTED15_10`](#field-bk4819-2E-0-0) | `rw` / `rw` | `0b000000`<br>`0x00` | No function described; reset 0x0204. |
| `9:8`<br>`0x0300` | [`TX_GAIN2`](#field-bk4819-2E-0-1) | `rw` / `rw` | `0b10`<br>`0x2` | Sub-audio TX gain 2: 00 +12, 01 +6, 10 0, 11 -6 dB. |
| `7:0`<br>`0x00FF` | [`UNDOCUMENTED7_0`](#field-bk4819-2E-0-2) | `rw` / `rw` | `0b00000100`<br>`0x04` | No function described; reset 0x0204. |

<a id="field-bk4819-2E-0-0"></a>
**Bits 15:10 · `UNDOCUMENTED15_10` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2E-0-1"></a>
**Bits 9:8 · `TX_GAIN2` — CTCSS/CDCSS TX gain 2**

Sub-audio TX level, stage 2 (after [REG_51&lt;6:0&gt;](reg-51.md)): 00 +12, 01 +6, 10 0, 11 -6 dB (measured within 0.1 dB on CTCSS).

<a id="field-bk4819-2E-0-2"></a>
**Bits 7:0 · `UNDOCUMENTED7_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2D](reg-2D.md) · [Next: REG_2F](reg-2F.md)
