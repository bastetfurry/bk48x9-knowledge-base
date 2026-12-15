# REG_0B — DTMF code and FSK status

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-0B.md) · [Differences](../differences.md)

**Reset:** `0xC702`

**Notes**

Measured on the UV-K5 V1 receiving NRZ frames from a BK4829, [REG_0B](reg-0B.md) polled during and read after each frame, 3 rounds; sync bits also on the RT-890. The sync-polarity bits 7:6 have the same meaning on both chips; they differ only in how long they stay set.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`CONSTANT15_14`](#field-bk4819-0B-0-0) | `one` / `ignored` | `0b11`<br>`0x3` | No function described; reset 0xC702. |
| `13:12`<br>`0x3000` | [`CONSTANT13_12`](#field-bk4819-0B-0-1) | `zero` / `ignored` | `0b00`<br>`0x0` | No function described; reset 0xC702. |
| `11:8`<br>`0x0F00` | [`DTMF_CODE`](#field-bk4819-0B-0-2) | `status` / `ignored` | `0b0111`<br>`0x7` | Last DTMF/5-tone code received, as hex. |
| `7`<br>`0x0080` | [`FSK_SYNC_EXPECTED`](#field-bk4819-0B-0-3) | `status` / `ignored` | `0b0`<br>`0x0` | FSK sync found with the expected polarity; set from the sync to the frame end. |
| `6`<br>`0x0040` | [`FSK_SYNC_OPPOSITE`](#field-bk4819-0B-0-4) | `status` / `ignored` | `0b0`<br>`0x0` | FSK sync found with the opposite polarity (data then arrive inverted); set until the frame end. |
| `5`<br>`0x0020` | [`FSK_RX_ACTIVE`](#field-bk4819-0B-0-5) | `status` / `ignored` | `0b0`<br>`0x0` | Undocumented; 1 from about one bit time after the sync to the frame end, cleared with bit 7. |
| `4`<br>`0x0010` | [`CRC_OK`](#field-bk4819-0B-0-6) | `status` / `ignored` | `0b0`<br>`0x0` | CRC result of the last frame received with RX CRC on; holds otherwise (UV-K5 V1). |
| `3`<br>`0x0008` | [`FSK_RX_COMPLETE`](#field-bk4819-0B-0-7) | `status` / `ignored` | `0b0`<br>`0x0` | Undocumented; 1 briefly at the frame end, around the RX-finished event; cleared with bits 7 and 5. |
| `2`<br>`0x0004` | [`RX_FIFO_NOT_EMPTY`](#field-bk4819-0B-0-8) | `status` / `ignored` | `0b0`<br>`0x0` | 1 while unread words wait in the RX FIFO; 0 once it is read empty. |
| `1`<br>`0x0002` | [`CONSTANT1`](#field-bk4819-0B-0-9) | `one` / `ignored` | `0b1`<br>`0x1` | No function described; reset 0xC702. |
| `0`<br>`0x0001` | [`CONSTANT0`](#field-bk4819-0B-0-10) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0xC702. |

<a id="field-bk4819-0B-0-0"></a>
**Bits 15:14 · `CONSTANT15_14` — Constant**

The bits always read 1 in the read-back matrix.

<a id="field-bk4819-0B-0-1"></a>
**Bits 13:12 · `CONSTANT13_12` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-0B-0-2"></a>
**Bits 11:8 · `DTMF_CODE` — DTMF code**

[REG_0B&lt;11:8&gt;](reg-0B.md#field-bk4819-0B-0-2) = the last DTMF/5-tone code received, as hex (0-9, A-D; * = E, # = F); it keeps the last code.

<a id="field-bk4819-0B-0-3"></a>
**Bits 7 · `FSK_SYNC_EXPECTED` — FSK sync, expected polarity**

1 when the sync word was found with the polarity the receiver expects: TX invert ([REG_59&lt;9&gt;](reg-59.md#field-bk4819-59-0-6)) and RX invert ([REG_59&lt;10&gt;](reg-59.md#field-bk4819-59-0-5)) equal, both 0 or both 1; the data then arrive correctly. Set from the sync (already 0.5 bit time after it) to the end of the frame, then 0 again although the receiver stays enabled: in drained frames 0 by about 1 bit time after the RX-finished event ([REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2)) at 300 and 1200 bit/s, still 1 at 0.2 bit time; frames that leave words in the RX FIFO keep it longer (1 in 24 of 30 at 0.8 bit time) (the BK4829 holds it until the next sync). Measured on the UV-K5 V1 receiving NRZ 1200 bit/s, 112-byte frames from a UV-K1 for all four invert combinations, [REG_0B](reg-0B.md) polled every 50 ms, 2 frames per combination per round, 3 rounds (24/24); also on the RT-890 with both inverts off.

<a id="field-bk4819-0B-0-4"></a>
**Bits 6 · `FSK_SYNC_OPPOSITE` — FSK sync, opposite polarity**

1 when the sync word was found inverted relative to the receiver's setting: exactly one of TX invert ([REG_59&lt;9&gt;](reg-59.md#field-bk4819-59-0-6)) and RX invert ([REG_59&lt;10&gt;](reg-59.md#field-bk4819-59-0-5)) set. The receiver still syncs, but every data bit arrives inverted. With both inverts set, bit 7 is set, not bit 6, so the bit does not mean 'sync with RX invert on'. Set from the sync to the end of the frame, like bit 7. Same measurement as bit 7 (24/24).

<a id="field-bk4819-0B-0-5"></a>
**Bits 5 · `FSK_RX_ACTIVE` — FSK frame being received**

Undocumented. 0 when no frame is being received (the read-back matrix always read 0). In FSK reception it sets about one bit time after [REG_0B&lt;7&gt;](reg-0B.md#field-bk4819-0B-0-3): 0 at 0.5 and 0.7 bit time after the sync, 1 at every read from 1.2 bit times after the sync to the end of the payload (36 reads at 300 and 1200 bit/s). That is why a read at the sync event finds it set only in some frames (94 of 333 at 1200 bit/s, 1 of 74 at 300 bit/s, where one bit lasts longer). It clears together with [REG_0B&lt;7&gt;](reg-0B.md#field-bk4819-0B-0-3) after the frame (see bit 7) and was never 1 without bit 7. It behaves as a 'frame in progress' flag; no other function was found. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders. Timing: a receive session that read [REG_0B](reg-0B.md) once at a chosen time, 1 read per frame, 50 frames at 300 bit/s and 28 at 1200 bit/s, sample times taken from the event log.

<a id="field-bk4819-0B-0-6"></a>
**Bits 4 · `CRC_OK` — CRC ok (documented)**

On the UV-K5 V1, read after the frame: 1 after a frame with a correct CRC, 0 after a frame with a wrong CRC or none, when the receiver has [REG_5C&lt;6&gt;](reg-5C.md#field-bk4819-5C-0-2) = 1; with RX CRC off it keeps its last value (3 rounds each: correct 1, wrong 0, missing 0, scrambled with correct CRC 1). An earlier RT-890 run read 1 also after frames without a CRC; that disagreement is not resolved. 2048-byte frames with CRC and scrambler: 1 at the end, 3/3 (UV-K1 and UV-K5 V1 receiving).

<a id="field-bk4819-0B-0-7"></a>
**Bits 3 · `FSK_RX_COMPLETE` — FSK frame complete**

Undocumented. 0 at the sync and at every read during the frame (up to 0.05 bit time before the RX-finished event). It sets at the frame end, around the RX-finished event ([REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2)): 1 in 107 of 107 drained frames read 0.2 bit time after [REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2) at 300 bit/s, and in the two reads that came just before the event was logged. It is then cleared together with [REG_0B&lt;7&gt;](reg-0B.md#field-bk4819-0B-0-3) and [REG_0B&lt;5&gt;](reg-0B.md#field-bk4819-0B-0-5) (see bit 7): in drained frames by about 1 bit time after [REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2) (0 in all 28 reads from 1.05 bit times on, at 300 and 1200 bit/s; at 0.8 bit time already 0 in 129 of 155 at 1200 bit/s); in frames that left words in the RX FIFO still 1 at 0.8 bit time in 24 of 30. It was never 1 without bit 7. So it marks a completed frame, like BK4829 [REG_0B&lt;3&gt;](reg-0B.md#field-bk4819-0B-0-7), but only for about one bit time. It is not an overflow flag (it was also set after 6-word frames that fit the FIFO). Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders. Timing: a receive session that read [REG_0B](reg-0B.md) once at a chosen time, 1 read per frame, 50 frames at 300 bit/s and 28 at 1200 bit/s, sample times taken from the event log.

<a id="field-bk4819-0B-0-8"></a>
**Bits 2 · `RX_FIFO_NOT_EMPTY` — RX FIFO not empty**

Undocumented. 1 at the end of every frame that left words in the RX FIFO (30 of 30: 6-16-word frames not drained, with and without an overflow), 0 at the sync and after every drained frame. Reading the FIFO empty with the receiver still enabled clears it (9 of 9). It does not report an overflow: 6- and 8-word frames that fit the 8-word FIFO set it the same way as 10-16-word frames. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4819-0B-0-9"></a>
**Bits 1 · `CONSTANT1` — Constant**

The bits always read 1 in the read-back matrix.

<a id="field-bk4819-0B-0-10"></a>
**Bits 0 · `CONSTANT0` — Constant**

The bits always read 0 in the read-back matrix.

---

[Previous: REG_0A](reg-0A.md) · [Next: REG_0C](reg-0C.md)
