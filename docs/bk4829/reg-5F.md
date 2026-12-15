# REG_5F — FSK FIFO data port

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-5F.md) · [Differences](../differences.md)

**Reset:** `0xC5E1`

**Notes**

The value read at reset is not a register value.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`FSK_FIFO`](#field-bk4829-5F-1-0) | `port` / `port` | `0b1100010111100001`<br>`0xC5E1` | FIFO port; TX FIFO is a 128-slot ring (underrun re-sends stale slots); RX ring overwrites. |

<a id="field-bk4829-5F-1-0"></a>
**Bits 15:0 · `FSK_FIFO` — FIFO data**

FIFO port, one 16-bit word per access. Bytes go on air low byte first, each MSB first (word 0x0123 is sent 23 01). Write: one word into the 128-word TX FIFO; fill at most 127 words before [REG_59&lt;11&gt;](reg-59.md#field-bk4829-59-0-4), then top up at [REG_02&lt;14&gt;](reg-02.md#field-bk4829-02-1-1) ([REG_5E&lt;9:3&gt;](reg-5E.md#field-bk4829-5E-1-1)). Read: one word from the 8-word RX FIFO; drain the [REG_5E&lt;2:0&gt;](reg-5E.md#field-bk4829-5E-1-2) count at each [REG_02&lt;12&gt;](reg-02.md#field-bk4829-02-1-3) and the rest at [REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2). With [REG_5C&lt;1&gt;](reg-5C.md#field-bk4829-5C-0-6) = 1 the RX FIFO holds one word per byte. Odd byte counts: the sender sends the last byte, but in the word format it never reaches the RX FIFO: the final read returns the stale word from 8 reads earlier (both chips, 3 rounds; 33, 255 and 31-byte frames); with [REG_5C&lt;1&gt;](reg-5C.md#field-bk4829-5C-0-6) = 1 it arrives. The read value when idle is meaningless. TX underrun: the TX FIFO is a 128-slot ring whose read pointer runs on through stale slots up to slot 127 and wraps to slot 0, re-sending the frame's first words, until the frame length is reached. A FIFO clear ([REG_59&lt;15&gt;](reg-59.md#field-bk4829-59-0-0)) sets both pointers to slot 0 but does not erase the slots; without a clear the next frame starts at the old read position (after a 150-word frame: slot 22). Predicted and found in all 3 frames of a sequence with known words in every slot, and consistent with the other 11 underrun frames of this chip. RX overrun: the 8-word RX FIFO is a ring that overwrites unread words: an un-drained 16-word frame left words 8-15, and after 4 words were read the next 8 reads returned words 12, 13, 14, 15, 8, 9, 10, 11 (3/3 each). No flag reports the loss: [REG_02&lt;13&gt;](reg-02.md#field-bk4829-02-1-2) still comes, and [REG_0B&lt;2&gt;](reg-0B.md#field-bk4829-0B-1-8) only shows that words are waiting. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

---

[Previous: REG_5E](reg-5E.md) · [Next: REG_60](reg-60.md)
