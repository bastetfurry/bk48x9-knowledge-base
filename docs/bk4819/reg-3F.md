# REG_3F — Interrupt enables

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-3F.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Enables for the [REG_02](reg-02.md) interrupt causes, same bit layout as [REG_02](reg-02.md). FSK reception on the UV-K5 V1 used 3002 (sync, RX FIFO almost full, RX done) and transmission 0xC000 (TX done, TX FIFO almost empty); the enabled causes arrived in [REG_02](reg-02.md). Per-bit gating measured on the BK4829 only.

**Usage**

FSK RX: [REG_3F](reg-3F.md) = 0x3002; FSK TX: 0xC000. Service: when [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) = 1, write [REG_02](reg-02.md) = 0, then read [REG_02](reg-02.md), once per request.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`EN_FSK_TX_DONE`](#field-bk4819-3F-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK TX done. |
| `14`<br>`0x4000` | [`EN_FSK_TX_FIFO_LOW`](#field-bk4819-3F-0-1) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK TX FIFO low. |
| `13`<br>`0x2000` | [`EN_FSK_RX_DONE`](#field-bk4819-3F-0-2) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK RX done. |
| `12`<br>`0x1000` | [`EN_FSK_RX_FIFO_HIGH`](#field-bk4819-3F-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK RX FIFO high. |
| `11`<br>`0x0800` | [`EN_DTMF_FOUND`](#field-bk4819-3F-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | Enable DTMF found. |
| `10`<br>`0x0400` | [`EN_SUBAUDIO_TAIL`](#field-bk4819-3F-0-5) | `rw` / `rw` | `0b0`<br>`0x0` | Enable sub-audio tail. |
| `9`<br>`0x0200` | [`EN_CDCSS_LOST`](#field-bk4819-3F-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CDCSS lost. |
| `8`<br>`0x0100` | [`EN_CDCSS_FOUND`](#field-bk4819-3F-0-7) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CDCSS found. |
| `7`<br>`0x0080` | [`EN_CTCSS_LOST`](#field-bk4819-3F-0-8) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CTCSS lost. |
| `6`<br>`0x0040` | [`EN_CTCSS_FOUND`](#field-bk4819-3F-0-9) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CTCSS found. |
| `5`<br>`0x0020` | [`EN_VOX_RELEASED`](#field-bk4819-3F-0-10) | `rw` / `rw` | `0b0`<br>`0x0` | Enable VOX released. |
| `4`<br>`0x0010` | [`EN_VOX_ON`](#field-bk4819-3F-0-11) | `rw` / `rw` | `0b0`<br>`0x0` | Enable VOX on. |
| `3`<br>`0x0008` | [`EN_SQ_CLOSED`](#field-bk4819-3F-0-12) | `rw` / `rw` | `0b0`<br>`0x0` | Enable squelch closed. |
| `2`<br>`0x0004` | [`EN_SQ_OPENED`](#field-bk4819-3F-0-13) | `rw` / `rw` | `0b0`<br>`0x0` | Enable squelch opened. |
| `1`<br>`0x0002` | [`EN_FSK_RX_SYNC`](#field-bk4819-3F-0-14) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK RX sync. |
| `0`<br>`0x0001` | [`RESERVED0`](#field-bk4819-3F-0-15) | `none` / `none` | `0b0`<br>`0x0` | No function described; outside the [REG_3F&lt;15:1&gt;](reg-3F.md) enables. |

<a id="field-bk4819-3F-0-0"></a>
**Bits 15 · `EN_FSK_TX_DONE` — Enable FSK TX done**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-1"></a>
**Bits 14 · `EN_FSK_TX_FIFO_LOW` — Enable FSK TX FIFO low**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-2"></a>
**Bits 13 · `EN_FSK_RX_DONE` — Enable FSK RX done**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-3"></a>
**Bits 12 · `EN_FSK_RX_FIFO_HIGH` — Enable FSK RX FIFO high**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-4"></a>
**Bits 11 · `EN_DTMF_FOUND` — Enable DTMF found**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-5"></a>
**Bits 10 · `EN_SUBAUDIO_TAIL` — Enable sub-audio tail**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-6"></a>
**Bits 9 · `EN_CDCSS_LOST` — Enable CDCSS lost**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-7"></a>
**Bits 8 · `EN_CDCSS_FOUND` — Enable CDCSS found**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-8"></a>
**Bits 7 · `EN_CTCSS_LOST` — Enable CTCSS lost**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-9"></a>
**Bits 6 · `EN_CTCSS_FOUND` — Enable CTCSS found**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-10"></a>
**Bits 5 · `EN_VOX_RELEASED` — Enable VOX released**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-11"></a>
**Bits 4 · `EN_VOX_ON` — Enable VOX on**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-12"></a>
**Bits 3 · `EN_SQ_CLOSED` — Enable squelch closed**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-13"></a>
**Bits 2 · `EN_SQ_OPENED` — Enable squelch opened**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-14"></a>
**Bits 1 · `EN_FSK_RX_SYNC` — Enable FSK RX sync**

One enable per flag, same bit layout as [REG_02](reg-02.md).

<a id="field-bk4819-3F-0-15"></a>
**Bits 0 · `RESERVED0` — Reserved**

Bit 0 is outside the [REG_3F&lt;15:1&gt;](reg-3F.md) enables; no function described.

---

[Previous: REG_3E](reg-3E.md) · [Next: REG_40](reg-40.md)
