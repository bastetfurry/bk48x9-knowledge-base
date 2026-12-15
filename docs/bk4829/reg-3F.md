# REG_3F — Interrupt enables

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-3F.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Enables for the [REG_02](reg-02.md) interrupt causes, same bit layout as [REG_02](reg-02.md). Each tested FSK cause ([REG_02&lt;15:12&gt;](reg-02.md) and [REG_02&lt;1&gt;](reg-02.md#field-bk4829-02-1-14)) whose enable is clear does not set [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13). Measured on the UV-K1 (BK4829) receiving NRZ 1200 bit/s frames from a BK4819 and sending its own, 3 rounds.

**Usage**

FSK RX: [REG_3F](reg-3F.md) = 0x3002; FSK TX: 0xC000. Service: when [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) = 1, write [REG_02](reg-02.md) = 0, then read [REG_02](reg-02.md), once per request.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`EN_FSK_TX_DONE`](#field-bk4829-3F-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK TX done. |
| `14`<br>`0x4000` | [`EN_FSK_TX_FIFO_LOW`](#field-bk4829-3F-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK TX FIFO low. |
| `13`<br>`0x2000` | [`EN_FSK_RX_DONE`](#field-bk4829-3F-1-2) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK RX done. |
| `12`<br>`0x1000` | [`EN_FSK_RX_FIFO_HIGH`](#field-bk4829-3F-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK RX FIFO high. |
| `11`<br>`0x0800` | [`EN_DTMF_FOUND`](#field-bk4829-3F-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | Enable DTMF found. |
| `10`<br>`0x0400` | [`EN_SUBAUDIO_TAIL`](#field-bk4829-3F-1-5) | `rw` / `rw` | `0b0`<br>`0x0` | Enable sub-audio tail. |
| `9`<br>`0x0200` | [`EN_CDCSS_LOST`](#field-bk4829-3F-1-6) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CDCSS lost. |
| `8`<br>`0x0100` | [`EN_CDCSS_FOUND`](#field-bk4829-3F-1-7) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CDCSS found. |
| `7`<br>`0x0080` | [`EN_CTCSS_LOST`](#field-bk4829-3F-1-8) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CTCSS lost. |
| `6`<br>`0x0040` | [`EN_CTCSS_FOUND`](#field-bk4829-3F-1-9) | `rw` / `rw` | `0b0`<br>`0x0` | Enable CTCSS found. |
| `5`<br>`0x0020` | [`EN_VOX_RELEASED`](#field-bk4829-3F-1-10) | `rw` / `rw` | `0b0`<br>`0x0` | Enable VOX released. |
| `4`<br>`0x0010` | [`EN_VOX_ON`](#field-bk4829-3F-1-11) | `rw` / `rw` | `0b0`<br>`0x0` | Enable VOX on. |
| `3`<br>`0x0008` | [`EN_SQ_CLOSED`](#field-bk4829-3F-1-12) | `rw` / `rw` | `0b0`<br>`0x0` | Enable squelch closed. |
| `2`<br>`0x0004` | [`EN_SQ_OPENED`](#field-bk4829-3F-1-13) | `rw` / `rw` | `0b0`<br>`0x0` | Enable squelch opened. |
| `1`<br>`0x0002` | [`EN_FSK_RX_SYNC`](#field-bk4829-3F-1-14) | `rw` / `rw` | `0b0`<br>`0x0` | Enable FSK RX sync. |
| `0`<br>`0x0001` | [`RESERVED0`](#field-bk4829-3F-1-15) | `none` / `none` | `0b0`<br>`0x0` | No function described; outside the [REG_3F&lt;15:1&gt;](reg-3F.md) enables. |

<a id="field-bk4829-3F-1-0"></a>
**Bits 15 · `EN_FSK_TX_DONE` — Enable FSK TX done**

Alone, only the TX-finished cause ([REG_02&lt;15&gt;](reg-02.md#field-bk4829-02-1-0)) arrives, at the end of the frame. Measured (3 rounds); with [REG_3F](reg-3F.md) = 0 no FSK cause sets [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13).

<a id="field-bk4829-3F-1-1"></a>
**Bits 14 · `EN_FSK_TX_FIFO_LOW` — Enable FSK TX FIFO low**

Alone, only the TX FIFO almost-empty cause ([REG_02&lt;14&gt;](reg-02.md#field-bk4829-02-1-1)) arrives. Measured (3 rounds); with [REG_3F](reg-3F.md) = 0 no FSK cause sets [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13).

<a id="field-bk4829-3F-1-2"></a>
**Bits 13 · `EN_FSK_RX_DONE` — Enable FSK RX done**

Alone, only the RX-finished cause ([REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2)) arrives, once per frame. Measured (3 rounds); with [REG_3F](reg-3F.md) = 0 no FSK cause sets [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13).

<a id="field-bk4829-3F-1-3"></a>
**Bits 12 · `EN_FSK_RX_FIFO_HIGH` — Enable FSK RX FIFO high**

Alone, only the RX FIFO almost-full causes ([REG_02&lt;12&gt;](reg-02.md#field-bk4829-02-1-3)) arrive, one per [REG_5E&lt;2:0&gt;](reg-5E.md#field-bk4829-5E-1-2) words. Measured (3 rounds); with [REG_3F](reg-3F.md) = 0 no FSK cause sets [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13).

<a id="field-bk4829-3F-1-4"></a>
**Bits 11 · `EN_DTMF_FOUND` — Enable DTMF found**

11 alone delivers the DTMF events.

<a id="field-bk4829-3F-1-5"></a>
**Bits 10 · `EN_SUBAUDIO_TAIL` — Enable sub-audio tail**

with 6-10 set the sub-audio and tail events arrive.

<a id="field-bk4829-3F-1-6"></a>
**Bits 9 · `EN_CDCSS_LOST` — Enable CDCSS lost**

with 6-10 set the sub-audio and tail events arrive.

<a id="field-bk4829-3F-1-7"></a>
**Bits 8 · `EN_CDCSS_FOUND` — Enable CDCSS found**

with 6-10 set the sub-audio and tail events arrive.

<a id="field-bk4829-3F-1-8"></a>
**Bits 7 · `EN_CTCSS_LOST` — Enable CTCSS lost**

with 6-10 set the sub-audio and tail events arrive.

<a id="field-bk4829-3F-1-9"></a>
**Bits 6 · `EN_CTCSS_FOUND` — Enable CTCSS found**

with 6-10 set the sub-audio and tail events arrive.

<a id="field-bk4829-3F-1-10"></a>
**Bits 5 · `EN_VOX_RELEASED` — Enable VOX released**

The other bits assumed as on the BK4819.

<a id="field-bk4829-3F-1-11"></a>
**Bits 4 · `EN_VOX_ON` — Enable VOX on**

The other bits assumed as on the BK4819.

<a id="field-bk4829-3F-1-12"></a>
**Bits 3 · `EN_SQ_CLOSED` — Enable squelch closed**

2 and 3 enable the squelch-open and squelch-closed events separately.

<a id="field-bk4829-3F-1-13"></a>
**Bits 2 · `EN_SQ_OPENED` — Enable squelch opened**

2 and 3 enable the squelch-open and squelch-closed events separately.

<a id="field-bk4829-3F-1-14"></a>
**Bits 1 · `EN_FSK_RX_SYNC` — Enable FSK RX sync**

Alone, only the sync cause ([REG_02&lt;1&gt;](reg-02.md#field-bk4829-02-1-14)) arrives, once per frame. Measured (3 rounds); with [REG_3F](reg-3F.md) = 0 no FSK cause sets [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13).

<a id="field-bk4829-3F-1-15"></a>
**Bits 0 · `RESERVED0` — Reserved**

Bit 0 is outside the [REG_3F&lt;15:1&gt;](reg-3F.md) enables; no function described.

---

[Previous: REG_3E](reg-3E.md) · [Next: REG_40](reg-40.md)
