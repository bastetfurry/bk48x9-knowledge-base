# REG_02 — Interrupt flags

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-02.md) · [Differences](../differences.md)

**Reset:** `0x0001`

**Notes**

Service and found/lost pairs as on the BK4819 (measured and confirmed): 2 squelch opened, 3 closed, 6 / 8 CTCSS/CDCSS match begins (within 0.03 s of a matching setting), 7 / 9 match ends (0.24 s CTCSS, 0.30 s CDCSS). FSK 15, 14, 13, 12, 1 as documented when serviced the documented way, at 1200 bit/s and above; with [REG_72](reg-72.md) below 0x2000 (below 793.5 bit/s) 13 did not come (see FSK_RX_DONE).

**Usage**

Service: when [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) = 1, write [REG_02](reg-02.md) (any value; this clears the request), then read [REG_02](reg-02.md) for the cause; repeat while [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) = 1. Any write clears the whole request; per-bit clear was not tested (`write_scope: any_write`).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`FSK_TX_DONE`](#field-bk4829-02-1-0) | `status` / `w1c` | `0b0`<br>`0x0` | FSK TX finished: once, at the frame end (about 1 ms after the last word at 1200 bit/s; at 300 bit/s before the last bit ends). |
| `14`<br>`0x4000` | [`FSK_TX_FIFO_LOW`](#field-bk4829-02-1-1) | `status` / `w1c` | `0b0`<br>`0x0` | FSK TX FIFO almost empty: when the level falls to [REG_5E&lt;9:3&gt;](reg-5E.md#field-bk4829-5E-1-1). |
| `13`<br>`0x2000` | [`FSK_RX_DONE`](#field-bk4829-02-1-2) | `status` / `w1c` | `0b0`<br>`0x0` | FSK RX finished, as documented when the receiver's [REG_72](reg-72.md) word is 0x2000 or above (793.5 bit/s); below that it does not come and the receiver runs on. |
| `12`<br>`0x1000` | [`FSK_RX_FIFO_HIGH`](#field-bk4829-02-1-3) | `status` / `w1c` | `0b0`<br>`0x0` | FSK RX FIFO almost full; can repeat within 1 ms with no new word. |
| `11`<br>`0x0800` | [`DTMF_FOUND`](#field-bk4829-02-1-4) | `status` / `w1c` | `0b0`<br>`0x0` | Exactly one event for each DTMF symbol detected. |
| `10`<br>`0x0400` | [`SUBAUDIO_TAIL`](#field-bk4829-02-1-5) | `status` / `w1c` | `0b0`<br>`0x0` | Not described; assumed as on the BK4819. |
| `9`<br>`0x0200` | [`CDCSS_LOST`](#field-bk4829-02-1-6) | `status` / `w1c` | `0b0`<br>`0x0` | CDCSS match ends 0.30 s after the code goes away. |
| `8`<br>`0x0100` | [`CDCSS_FOUND`](#field-bk4829-02-1-7) | `status` / `w1c` | `0b0`<br>`0x0` | CDCSS match begins within 0.03 s of a matching setting. |
| `7`<br>`0x0080` | [`CTCSS_LOST`](#field-bk4829-02-1-8) | `status` / `w1c` | `0b0`<br>`0x0` | CTCSS match ends 0.24 s after the tone goes away. |
| `6`<br>`0x0040` | [`CTCSS_FOUND`](#field-bk4829-02-1-9) | `status` / `w1c` | `0b0`<br>`0x0` | CTCSS match begins within 0.03 s of a matching setting. |
| `5`<br>`0x0020` | [`VOX_RELEASED`](#field-bk4829-02-1-10) | `status` / `w1c` | `0b0`<br>`0x0` | Not measured on this chip; assumed as on the BK4819. |
| `4`<br>`0x0010` | [`VOX_ON`](#field-bk4829-02-1-11) | `status` / `w1c` | `0b0`<br>`0x0` | Not measured on this chip; assumed as on the BK4819. |
| `3`<br>`0x0008` | [`SQ_CLOSED`](#field-bk4829-02-1-12) | `status` / `w1c` | `0b0`<br>`0x0` | Squelch closed; the reverse of the Beken name. |
| `2`<br>`0x0004` | [`SQ_OPENED`](#field-bk4829-02-1-13) | `status` / `w1c` | `0b0`<br>`0x0` | Squelch opened; the reverse of the Beken name. |
| `1`<br>`0x0002` | [`FSK_RX_SYNC`](#field-bk4829-02-1-14) | `status` / `w1c` | `0b0`<br>`0x0` | FSK RX sync, as documented. |
| `0`<br>`0x0001` | [`RESERVED0`](#field-bk4829-02-1-15) | `none` / `none` | `0b1`<br>`0x1` | No function described; reset 1. |

<a id="field-bk4829-02-1-0"></a>
**Bits 15 · `FSK_TX_DONE` — FSK TX done**

FSK TX finished, as documented: once per frame, 0.02-0.1 word time after the end of the last payload word at 1200 bit/s; 282 frames of 1-2048 bytes with 14 at every almost-empty point and 15 last (refill at 14), serviced the documented way. The earlier finding that 15 came at the first FIFO-low point came from a time-based refill and is superseded. At 300 bit/s 15 comes before the last bit is fully sent: clearing [REG_59&lt;11&gt;](reg-59.md#field-bk4829-59-0-4) at 15 corrupted the last data bit at a BK4819 receiver in 10 of 20 frames (screening 2 of 8, confirmation 7 of 9, follow-up 1 of 3); keeping [REG_59&lt;11&gt;](reg-59.md#field-bk4829-59-0-4) set for 0.6 s more, 0 of 3. In timed tests (6 and 8 rounds) clearing [REG_59&lt;11&gt;](reg-59.md#field-bk4829-59-0-4) at 15 lost the last bit in 6 of 14 frames; holds of 0.3-1.0 ms after 15 lost it in 0 of 6, 1.0-1.9 ms in 1 of 8 (at 1.17 ms), 1.9-4.3 ms in 0 of 16, and 5.6-42.1 ms in 0 of 24: hold [REG_59&lt;11&gt;](reg-59.md#field-bk4829-59-0-4) at least about 2 ms after 15 at 300 bit/s. Cleared 0-2 ms before 15 came, the frame still ended with at most the last bit wrong (7 of 16 frames). At 1200 bit/s, 0 of 102 frames cleared at 15 had such an error. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4829-02-1-1"></a>
**Bits 14 · `FSK_TX_FIFO_LOW` — FSK TX FIFO low**

FSK TX FIFO almost empty, as documented: rises when a word is taken and the level falls to [REG_5E&lt;9:3&gt;](reg-5E.md#field-bk4829-5E-1-1) (not when the FIFO is filled exactly to it); 282 frames. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4829-02-1-2"></a>
**Bits 13 · `FSK_RX_DONE` — FSK RX done**

13 FSK RX finished: at the end of the payload, as documented, at 800 bit/s and above (800, 850, 900, 1050, 1200, 2400 and 4800 bit/s measured; 15 of 15 frames at 800-1200 bit/s in one test). Below that it never comes: 0 of 40 frames at 300, 450, 600 and 750 bit/s (32-byte NRZ frames from a BK4819; 25 at 300/600 bit/s in a first test, 15 at 300-750 bit/s in a second), although the payload arrived byte-exact; the threshold lies between 750 and 800 bit/s in 3 of 3 rounds. In a test of [REG_72](reg-72.md) words around it, the receiver's [REG_72](reg-72.md) word decides: words of 0x2000 and above (793.5 bit/s) give it, words below do not, independent of the sender's word: 0x1F00, 0x1FC0 and 0x1FFF gave no RX finished (8 of 8 synced frames; one more did not sync), 0x2000, 0x2040 and 0x2100 gave it (9 of 9); with the sender at 0x2000 and the receiver at 0x1FFF it did not come (3 of 3), the other way round it came (3 of 3). At 600 bit/s it did not come with CRC on (3 of 3; [REG_0B&lt;4&gt;](reg-0B.md#field-bk4829-0B-1-6) then read 0 although the payload was correct, where 1200 bit/s CRC frames read 1), nor with 8- and 128-byte frames (3 of 3 each). At 4800 bit/s (word 0xC195, bit 13 clear) it comes, so the boundary is the word value, not bit 13. Why the receiver works this way is not known. The receiver then does not stop at the length ([REG_5D](reg-5D.md)): read on, it delivered words past the payload (the unmodulated carrier and noise after the frame, mostly 0x0000) up to the test's limit of 48 extra words, 3 of 3 at 600 bit/s; left unread, the FIFO gives one more 12 four words after the payload and then none. Below 0x2000 read the payload by word count and clear [REG_59&lt;12&gt;](reg-59.md#field-bk4829-59-0-3) yourself; [REG_0B&lt;3&gt;](reg-0B.md#field-bk4829-0B-1-7) stays 0. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4829-02-1-3"></a>
**Bits 12 · `FSK_RX_FIFO_HIGH` — FSK RX FIFO high**

FSK RX FIFO almost full: rises when the RX FIFO reaches [REG_5E&lt;2:0&gt;](reg-5E.md#field-bk4829-5E-1-2) words, N word times after the sync and then every N words. It can repeat: a second request within 2 ms of a serviced one, with no new word in the FIFO. Reading N words on it reads ahead into stale data and shifts the rest of the frame. Seen on the UV-K5 V1 in 3 of 4029 events (1.6 ms after the previous one) and on the UV-K1 (1-2 per frame of 131-259 events, 0.3-0.6 ms after). Guard: read at most the words due since the sync (time / word time). With the receiver's [REG_72](reg-72.md) below 0x2000 (793.5 bit/s) it keeps coming every N words after the payload for as long as the FIFO is read, because the receiver runs on past the length (see FSK_RX_DONE). Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4829-0C-1-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4829-02-1-4"></a>
**Bits 11 · `DTMF_FOUND` — DTMF found**

11: exactly one event for each DTMF symbol detected (with [REG_24&lt;3:0&gt;](reg-24.md#field-bk4829-24-1-5) = 15).

<a id="field-bk4829-02-1-5"></a>
**Bits 10 · `SUBAUDIO_TAIL` — Sub-audio tail**

Not described in the BK4829 statement; assumed as on the BK4819.

<a id="field-bk4829-02-1-6"></a>
**Bits 9 · `CDCSS_LOST` — CDCSS lost**

7 / 9 match ends (0.24 s CTCSS, 0.30 s CDCSS); the reverse of the Beken names.

<a id="field-bk4829-02-1-7"></a>
**Bits 8 · `CDCSS_FOUND` — CDCSS found**

6 / 8 CTCSS/CDCSS match begins (within 0.03 s of a matching setting); the reverse of the Beken names.

<a id="field-bk4829-02-1-8"></a>
**Bits 7 · `CTCSS_LOST` — CTCSS lost**

7 / 9 match ends (0.24 s CTCSS, 0.30 s CDCSS); the reverse of the Beken names.

<a id="field-bk4829-02-1-9"></a>
**Bits 6 · `CTCSS_FOUND` — CTCSS found**

6 / 8 CTCSS/CDCSS match begins (within 0.03 s of a matching setting); the reverse of the Beken names.

<a id="field-bk4829-02-1-10"></a>
**Bits 5 · `VOX_RELEASED` — VOX released**

VOX (4/5) not measured on this chip.

<a id="field-bk4829-02-1-11"></a>
**Bits 4 · `VOX_ON` — VOX on**

VOX (4/5) not measured on this chip.

<a id="field-bk4829-02-1-12"></a>
**Bits 3 · `SQ_CLOSED` — Squelch closed**

2 squelch opened, 3 closed; the reverse of the Beken names.

<a id="field-bk4829-02-1-13"></a>
**Bits 2 · `SQ_OPENED` — Squelch opened**

2 squelch opened, 3 closed; the reverse of the Beken names.

<a id="field-bk4829-02-1-14"></a>
**Bits 1 · `FSK_RX_SYNC` — FSK RX sync**

1 FSK RX sync, as documented, at every rate that synced (300-6000 bit/s); with [REG_72](reg-72.md) below 0x2000 (below 793.5 bit/s) the frame then ends without 13 (see FSK_RX_DONE).

<a id="field-bk4829-02-1-15"></a>
**Bits 0 · `RESERVED0` — Reserved**

[REG_02](reg-02.md) is not in the per-bit read-back matrix.

---

[Previous: REG_01](reg-01.md) · [Next: REG_03](reg-03.md)
