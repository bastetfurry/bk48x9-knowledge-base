# REG_0B — DTMF code and FSK status

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-0B.md) · [Differences](../differences.md)

**Reset:** `0xCF02`

**Notes**

Measured on the UV-K1 (BK4829) receiving NRZ 1200 bit/s frames from a BK4819 and sending its own, 3 rounds. Differences from the BK4819: bit 7 or 6 stays set after the frame until the next sync (the BK4819 clears it at the frame end), and bit 3 marks a completed frame until RX enable is cleared (on the BK4819 only for about one bit time after RX done). Bit 2, RX FIFO not empty, is the same on both chips; neither chip reports an RX FIFO overflow in [REG_0B](reg-0B.md). The meaning of bits 7:6 is the same on both chips; the CRC flag behaves the same at [REG_72](reg-72.md) 0x2000 and above, but is not reported below 0x2000 (see CRC_OK).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`CONSTANT15_14`](#field-bk4829-0B-1-0) | `one` / `ignored` | `0b11`<br>`0x3` | No function described; reset 0xCF02. |
| `13:12`<br>`0x3000` | [`CONSTANT13_12`](#field-bk4829-0B-1-1) | `zero` / `ignored` | `0b00`<br>`0x0` | No function described; reset 0xCF02. |
| `11:8`<br>`0x0F00` | [`DTMF_CODE`](#field-bk4829-0B-1-2) | `status` / `ignored` | `0b1111`<br>`0xF` | Last DTMF code received, as hex; measured. |
| `7`<br>`0x0080` | [`FSK_SYNC_EXPECTED`](#field-bk4829-0B-1-3) | `status` / `ignored` | `0b0`<br>`0x0` | FSK sync found with the expected polarity. |
| `6`<br>`0x0040` | [`FSK_SYNC_OPPOSITE`](#field-bk4829-0B-1-4) | `status` / `ignored` | `0b0`<br>`0x0` | FSK sync found with the opposite polarity. |
| `5`<br>`0x0020` | [`CONSTANT5`](#field-bk4829-0B-1-5) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0xCF02. |
| `4`<br>`0x0010` | [`CRC_OK`](#field-bk4829-0B-1-6) | `status` / `ignored` | `0b0`<br>`0x0` | CRC result of the last frame received with RX CRC on; holds otherwise. Not reported when the receiver's [REG_72](reg-72.md) is below 0x2000. |
| `3`<br>`0x0008` | [`FSK_RX_COMPLETE`](#field-bk4829-0B-1-7) | `status` / `ignored` | `0b0`<br>`0x0` | 1 from RX finished ([REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2)) until RX enable is cleared; stays 0 when RX finished does not come. |
| `2`<br>`0x0004` | [`RX_FIFO_NOT_EMPTY`](#field-bk4829-0B-1-8) | `status` / `ignored` | `0b0`<br>`0x0` | 1 while unread words wait in the RX FIFO; 0 once it is read empty or RX is disabled. |
| `1`<br>`0x0002` | [`CONSTANT1`](#field-bk4829-0B-1-9) | `one` / `ignored` | `0b1`<br>`0x1` | No function described; reset 0xCF02. |
| `0`<br>`0x0001` | [`CONSTANT0`](#field-bk4829-0B-1-10) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0xCF02. |

<a id="field-bk4829-0B-1-0"></a>
**Bits 15:14 · `CONSTANT15_14` — Constant**

The bits always read 1 in the read-back matrix.

<a id="field-bk4829-0B-1-1"></a>
**Bits 13:12 · `CONSTANT13_12` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-0B-1-2"></a>
**Bits 11:8 · `DTMF_CODE` — DTMF code**

[REG_0B&lt;11:8&gt;](reg-0B.md#field-bk4829-0B-1-2) as on the BK4819 (measured): the last DTMF code received, 0-9 and A-D as hex, * = E, # = F; it keeps the last code.

<a id="field-bk4829-0B-1-3"></a>
**Bits 7 · `FSK_SYNC_EXPECTED` — FSK sync, expected polarity**

Sets when the sync word is found with the polarity the RX expects: both ends normal, or TX invert ([REG_59&lt;9&gt;](reg-59.md#field-bk4829-59-0-6)) and RX invert ([REG_59&lt;10&gt;](reg-59.md#field-bk4829-59-0-5)) both set. The data then arrives correctly. Holds until the next sync.

<a id="field-bk4829-0B-1-4"></a>
**Bits 6 · `FSK_SYNC_OPPOSITE` — FSK sync, opposite polarity**

Sets when the sync word is found inverted relative to the RX setting (one of TX invert [REG_59&lt;9&gt;](reg-59.md#field-bk4829-59-0-6) and RX invert [REG_59&lt;10&gt;](reg-59.md#field-bk4829-59-0-5) set). The receiver still syncs, but every data bit arrives inverted. The BK4819 behaves the same (all four combinations measured).

<a id="field-bk4829-0B-1-5"></a>
**Bits 5 · `CONSTANT5` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-0B-1-6"></a>
**Bits 4 · `CRC_OK` — CRC ok (documented)**

Updated at the end of a frame only when the receiver has CRC enabled ([REG_5C&lt;6&gt;](reg-5C.md#field-bk4829-5C-0-2) = 1): 1 = CRC pass, 0 = fail (wrong CRC or none sent); 3 rounds each, scrambled frames included. With RX CRC off it keeps its last value, so it can read 1 on frames without a CRC. 2048-byte frames with CRC and scrambler: 1 at the end, 3/3 (UV-K1 and UV-K5 V1 receiving). Exception: with the receiver's [REG_72](reg-72.md) below 0x2000 (793.5 bit/s), where [REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2) does not come, the flag is not a CRC result: at 600 bit/s with CRC on at both ends it read 0 at the end of 3 of 3 frames whose payload arrived byte-exact ([REG_0B](reg-0B.md) = 0xC886), while CRC frames at 1200 bit/s read 1 (0xC09A). The hardware CRC result is not available there; whether the CRC bytes can be read from the FIFO instead was not tested.

<a id="field-bk4829-0B-1-7"></a>
**Bits 3 · `FSK_RX_COMPLETE` — FSK RX frame complete**

Undocumented. 0 at the sync and during the frame; 1 from the RX-finished event ([REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2)) on, held while the receiver stays enabled, also after the FIFO has been read empty (9 of 9), and 0 again when [REG_59&lt;12&gt;](reg-59.md#field-bk4829-59-0-3) is cleared. Where [REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2) does not come ([REG_72](reg-72.md) below 0x2000, see [REG_02](reg-02.md)) it stayed 0 (15 of 15 frames at 300-750 bit/s, and every such frame in a test of [REG_72](reg-72.md) words around 0x2000). Bits 3 and 2 read together give the values 0-3 seen at the RX events of a frame: 0 at the sync, 1 while words wait, 2 after a drained frame, 3 at the end of a frame with words left. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4829-0B-1-8"></a>
**Bits 2 · `RX_FIFO_NOT_EMPTY` — RX FIFO not empty**

Undocumented. 1 while unread words wait in the RX FIFO: between the drains during a frame, and at the end of every frame that left words in the FIFO (30 of 30 frames of 6-16 words not drained, with and without an overflow); 0 at the sync and after a drained frame. Reading the FIFO empty with the receiver still enabled clears it (9 of 9); clearing [REG_59&lt;12&gt;](reg-59.md#field-bk4829-59-0-3) clears it too. It does not report an overflow: 6- and 8-word frames that fit the 8-word FIFO set it the same way. With [REG_72](reg-72.md) below 0x2000 (below 793.5 bit/s) it is 1 at the end because the receiver keeps delivering words past the frame ([REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2)). Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4829-0B-1-9"></a>
**Bits 1 · `CONSTANT1` — Constant**

The bits always read 1 in the read-back matrix.

<a id="field-bk4829-0B-1-10"></a>
**Bits 0 · `CONSTANT0` — Constant**

The bits always read 0 in the read-back matrix.

---

[Previous: REG_0A](reg-0A.md) · [Next: REG_0C](reg-0C.md)
