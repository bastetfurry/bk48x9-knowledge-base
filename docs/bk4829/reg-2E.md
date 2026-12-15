# REG_2E — CTCSS/CDCSS TX gain 2

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-2E.md) · [Differences](../differences.md)

**Reset:** `0x9608`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`UNDOCUMENTED15_10`](#field-bk4829-2E-1-0) | `rw` / `rw` | `0b100101`<br>`0x25` | No function described; reset 0x9608. |
| `9:8`<br>`0x0300` | [`TX_GAIN2`](#field-bk4829-2E-1-1) | `rw` / `rw` | `0b10`<br>`0x2` | Sub-audio TX gain 2: 00 +12, 01 +6, 10 0, 11 -6 dB. |
| `7:0`<br>`0x00FF` | [`UNDOCUMENTED7_0`](#field-bk4829-2E-1-2) | `rw` / `rw` | `0b00001000`<br>`0x08` | No function described; reset 0x9608. |

<a id="field-bk4829-2E-1-0"></a>
**Bits 15:10 · `UNDOCUMENTED15_10` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2E-1-1"></a>
**Bits 9:8 · `TX_GAIN2` — CTCSS/CDCSS TX gain 2**

As on the BK4819: 00 +12, 01 +6, 10 0, 11 -6 dB (measured).

<a id="field-bk4829-2E-1-2"></a>
**Bits 7:0 · `UNDOCUMENTED7_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2D](reg-2D.md) · [Next: REG_2F](reg-2F.md)
