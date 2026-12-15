# REG_5F — FSK FIFO data port

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-5F.md) · [Differences](../differences.md)

**Reset:** `0x4EF5`

**Notes**

The value read at reset is not a register value.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`FSK_FIFO`](#field-bk4819-5F-0-0) | `port` / `port` | `0b0100111011110101`<br>`0x4EF5` | FIFO port; TX underrun repeats one stale word; a full RX FIFO drops new words. |

<a id="field-bk4819-5F-0-0"></a>
**Bits 15:0 · `FSK_FIFO` — FIFO data**

FIFO port, one 16-bit word per access. Bytes go on air low byte first, each MSB first (word 0x0123 is sent 23 01). Write: one word into the 128-word TX FIFO; fill at most 127 words before [REG_59&lt;11&gt;](reg-59.md#field-bk4819-59-0-4), then top up at [REG_02&lt;14&gt;](reg-02.md#field-bk4819-02-0-1) ([REG_5E&lt;9:3&gt;](reg-5E.md#field-bk4819-5E-0-1)). Read: one word from the 8-word RX FIFO; drain the [REG_5E&lt;2:0&gt;](reg-5E.md#field-bk4819-5E-0-2) count at each [REG_02&lt;12&gt;](reg-02.md#field-bk4819-02-0-3) and the rest at [REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2). With [REG_5C&lt;1&gt;](reg-5C.md#field-bk4819-5C-0-6) = 1 the RX FIFO holds one word per byte. Odd byte counts: the sender sends the last byte, but in the word format it never reaches the RX FIFO: the final read returns the stale word from 8 reads earlier (both chips, 3 rounds; 33, 255 and 31-byte frames); with [REG_5C&lt;1&gt;](reg-5C.md#field-bk4819-5C-0-6) = 1 it arrives. The read value when idle is meaningless. TX underrun: the chip repeats one word to the end of the frame length: the stale content of the slot at the write pointer (the next slot to be written); the read pointer stops at the write pointer. A FIFO clear ([REG_59&lt;15&gt;](reg-59.md#field-bk4819-59-0-0)) sets both pointers to slot 0 but does not erase the slots; without a clear both continue. Predicted and found in all 3 frames of a sequence with known words in every slot (clear + 126 words: slot 126 repeated; clear + 100 words: slot 100; no clear + 60 words after a 100-word frame: slot 32), and consistent with the other 11 underrun frames of this chip. RX overrun: when the 8-word FIFO is full, further words are dropped: an un-drained 16-word frame left words 0-7, and after 4 words were read it held words 4-11 (3/3 each). No flag reports the loss: [REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2) still comes, and [REG_0B&lt;2&gt;](reg-0B.md#field-bk4819-0B-0-8) only shows that words are waiting. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

---

[Previous: REG_5E](reg-5E.md) · [Next: REG_60](reg-60.md)
