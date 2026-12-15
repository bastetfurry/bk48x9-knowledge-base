# REG_5E — FSK FIFO thresholds

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-5E.md) · [Differences](../differences.md)

**Reset:** `0x3044`

**Notes**

FIFO thresholds, both in words, as on the BK4819. The BK4829 reset value is 0x3044 (TX threshold 8, RX threshold 4); the BK4819 reset value is 0x3204. Measured on the UV-K1 (BK4829) receiving NRZ 1200 bit/s frames from a BK4819 and sending its own, 3 rounds.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`UNDOCUMENTED15_10`](#field-bk4829-5E-1-0) | `rw` / `rw` | `0b001100`<br>`0x0C` | No function described; reset 0x3044. |
| `9:3`<br>`0x03F8` | [`FSK_TX_THRESH`](#field-bk4829-5E-1-1) | `rw` / `rw` | `0b0001000`<br>`0x08` | TX FIFO almost-empty threshold in words; the event fires when the level falls to it. |
| `2:0`<br>`0x0007` | [`FSK_RX_THRESH`](#field-bk4829-5E-1-2) | `rw` / `rw` | `0b100`<br>`0x4` | RX FIFO almost-full threshold in words; events every N words from the sync. |

<a id="field-bk4829-5E-1-0"></a>
**Bits 15:10 · `UNDOCUMENTED15_10` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-5E-1-1"></a>
**Bits 9:3 · `FSK_TX_THRESH` — TX FIFO threshold**

TX FIFO almost-empty threshold T, in words. [REG_02&lt;14&gt;](reg-02.md#field-bk4829-02-1-1) rises when a word is taken from the FIFO and the level falls to T. A FIFO filled to exactly T gives no event: 64 words with T = 64 sent the frame with only [REG_02&lt;15&gt;](reg-02.md#field-bk4829-02-1-0), 3/3 on each chip, while T = 63 fired at the first payload word. With 126 words pre-filled the event came at the start of payload word 125 - T (within 0.25 word) for T = 16, 32, 63, 64 and 100, 3 rounds on each chip. Same on both chips. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4829-5E-1-2"></a>
**Bits 2:0 · `FSK_RX_THRESH` — RX FIFO threshold**

RX FIFO almost-full threshold N, in words (1-7). [REG_02&lt;12&gt;](reg-02.md#field-bk4829-02-1-3) rises N word times after the sync (1.06, 2.06, 4.07 and 7.06 word times for N = 1, 2, 4, 7) and then every N words (N +- 0.03 words), 3 rounds on each chip. Reading N words per event without a time guard recovered 22 of 24 frames (N = 1, 2, 4, 7, both chips, N = 7 included); the 2 failures (BK4829, N = 2) each followed a second [REG_02&lt;12&gt;](reg-02.md#field-bk4829-02-1-3) 0.4-0.5 ms after a serviced one, with no new word in the FIFO (see [REG_02](reg-02.md)). Guard: read at most the words due since the sync (time since the sync / word time); with that guard every long frame of the round was recovered. With N = 4 the FIFO must be drained within 4 word times of the event (27 ms at 2400 bit/s). Same on both chips. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

---

[Previous: REG_5D](reg-5D.md) · [Next: REG_5F](reg-5F.md)
