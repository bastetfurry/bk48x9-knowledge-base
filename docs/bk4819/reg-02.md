# REG_02 — Interrupt flags

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-02.md) · [Differences](../differences.md)

**Reset:** `0x0001`

**Notes**

Layout: 15 FSK TX finished, 14 FSK TX FIFO almost empty, 13 FSK RX finished, 12 FSK RX FIFO almost full, 11 DTMF/5-tone found, 10 CTCSS/CDCSS tail, 9/8 CDCSS, 7/6 CTCSS, 5/4 VOX, 3/2 squelch (event pairs: which bit means what is below; the Beken found/lost names are swapped), 1 FSK RX sync. Measured: 15 (0.15-0.3 word time after the last payload word, 2-4 ms at 1200 bit/s), 13, 12, 1. Every found/lost pair in the Beken list is reversed (measured with the service and confirmed; the same on the BK4829 for 2/3 and 6-9): 2 = squelch opened (carrier arrived), 3 = squelch closed; 4 = VOX turned on, 5 = VOX released (after the hang time set in [REG_7A](reg-7A.md)); 6 = the CTCSS tone in [REG_07](reg-07.md) is now received, 7 = it is no longer received; 8 = the CDCSS code in [REG_08](reg-08.md) is now received, 9 = no longer.

**Usage**

Service: when [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) = 1, write [REG_02](reg-02.md) (any value; this clears the request), then read [REG_02](reg-02.md) for the cause; repeat while [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) = 1. Any write clears the whole request; per-bit clear was not tested (`write_scope: any_write`).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`FSK_TX_DONE`](#field-bk4819-02-0-0) | `status` / `w1c` | `0b0`<br>`0x0` | FSK TX finished: once, at the end of the frame (2-4 ms after the last word at 1200 bit/s). |
| `14`<br>`0x4000` | [`FSK_TX_FIFO_LOW`](#field-bk4819-02-0-1) | `status` / `w1c` | `0b0`<br>`0x0` | FSK TX FIFO almost empty: when the level falls to [REG_5E&lt;9:3&gt;](reg-5E.md#field-bk4819-5E-0-1). |
| `13`<br>`0x2000` | [`FSK_RX_DONE`](#field-bk4819-02-0-2) | `status` / `w1c` | `0b0`<br>`0x0` | FSK RX finished. |
| `12`<br>`0x1000` | [`FSK_RX_FIFO_HIGH`](#field-bk4819-02-0-3) | `status` / `w1c` | `0b0`<br>`0x0` | FSK RX FIFO almost full; can repeat within 2 ms with no new word. |
| `11`<br>`0x0800` | [`DTMF_FOUND`](#field-bk4819-02-0-4) | `status` / `w1c` | `0b0`<br>`0x0` | DTMF/5-tone found; documented, no BK4819 bench entry. |
| `10`<br>`0x0400` | [`SUBAUDIO_TAIL`](#field-bk4819-02-0-5) | `status` / `w1c` | `0b0`<br>`0x0` | CTCSS/CDCSS tail; also fired just before a 6. |
| `9`<br>`0x0200` | [`CDCSS_LOST`](#field-bk4819-02-0-6) | `status` / `w1c` | `0b0`<br>`0x0` | CDCSS code in [REG_08](reg-08.md) no longer received; about 0.2-0.35 s after it goes away. |
| `8`<br>`0x0100` | [`CDCSS_FOUND`](#field-bk4819-02-0-7) | `status` / `w1c` | `0b0`<br>`0x0` | CDCSS code in [REG_08](reg-08.md) now received. |
| `7`<br>`0x0080` | [`CTCSS_LOST`](#field-bk4819-02-0-8) | `status` / `w1c` | `0b0`<br>`0x0` | CTCSS tone in [REG_07](reg-07.md) no longer received; about 0.2-0.35 s after it goes away. |
| `6`<br>`0x0040` | [`CTCSS_FOUND`](#field-bk4819-02-0-9) | `status` / `w1c` | `0b0`<br>`0x0` | CTCSS tone in [REG_07](reg-07.md) now received. |
| `5`<br>`0x0020` | [`VOX_RELEASED`](#field-bk4819-02-0-10) | `status` / `w1c` | `0b0`<br>`0x0` | VOX released after the [REG_7A](reg-7A.md) hang time. |
| `4`<br>`0x0010` | [`VOX_ON`](#field-bk4819-02-0-11) | `status` / `w1c` | `0b0`<br>`0x0` | VOX turned on. |
| `3`<br>`0x0008` | [`SQ_CLOSED`](#field-bk4819-02-0-12) | `status` / `w1c` | `0b0`<br>`0x0` | Squelch closed. |
| `2`<br>`0x0004` | [`SQ_OPENED`](#field-bk4819-02-0-13) | `status` / `w1c` | `0b0`<br>`0x0` | Squelch opened (carrier arrived). |
| `1`<br>`0x0002` | [`FSK_RX_SYNC`](#field-bk4819-02-0-14) | `status` / `w1c` | `0b0`<br>`0x0` | FSK RX sync. |
| `0`<br>`0x0001` | [`RESERVED0`](#field-bk4819-02-0-15) | `none` / `none` | `0b1`<br>`0x1` | No function described; reset 1. |

<a id="field-bk4819-02-0-0"></a>
**Bits 15 · `FSK_TX_DONE` — FSK TX done**

FSK TX finished. Rises once per frame, 0.15-0.3 word time after the end of the last payload word (2-4 ms at 1200 bit/s); 295 frames of 1-2048 bytes in the first test set, and 24 more of 246-258 bytes in a second, all with 15 last (319 frames). The earlier '30-40 ms after the frame end' was the polling delay of the service. One 254-byte frame in a separate run showed 15 instead of 14 at the first almost-empty point and ended there. The session read [REG_02](reg-02.md) = 0x8000 at the exact time [REG_02&lt;14&gt;](reg-02.md#field-bk4819-02-0-1) was due, and never read 0x4000 in that frame. It did not recur in 100 repeats: 40 of the 246-258-byte length set (16 in 2 rounds of the first test, 24 in 3 rounds of a second) and 60 of the same 254-byte frame with the same FIFO refill (3 rounds), all with 14 at every almost-empty point and 15 last; two 250-byte repeats of the first test had receive errors, both at repeated [REG_02&lt;12&gt;](reg-02.md#field-bk4819-02-0-3) requests on the receiving UV-K1 under an early, loose drain guard, not at this sender. So it is 1 event in about 420 BK4819 TX frames, and the cause is not known; a misread of [REG_02](reg-02.md) is possible but not shown (6,000 read-backs of fixed register values over the radio's serial link had no error). Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4819-02-0-1"></a>
**Bits 14 · `FSK_TX_FIFO_LOW` — FSK TX FIFO low**

FSK TX FIFO almost empty: rises when a word is taken and the level falls to [REG_5E&lt;9:3&gt;](reg-5E.md#field-bk4819-5E-0-1) (not when the FIFO is filled exactly to it). In all 319 frames every 14 came before the single 15. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4819-02-0-2"></a>
**Bits 13 · `FSK_RX_DONE` — FSK RX done**

13 FSK RX finished.

<a id="field-bk4819-02-0-3"></a>
**Bits 12 · `FSK_RX_FIFO_HIGH` — FSK RX FIFO high**

FSK RX FIFO almost full: rises when the RX FIFO reaches [REG_5E&lt;2:0&gt;](reg-5E.md#field-bk4819-5E-0-2) words, N word times after the sync and then every N words. It can repeat: a second request within 2 ms of a serviced one, with no new word in the FIFO. Reading N words on it reads ahead into stale data and shifts the rest of the frame. Seen on the UV-K5 V1 in 3 of 4029 events (1.6 ms after the previous one) and on the UV-K1 (1-2 per frame of 131-259 events, 0.3-0.6 ms after). Guard: read at most the words due since the sync (time / word time). Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

<a id="field-bk4819-02-0-4"></a>
**Bits 11 · `DTMF_FOUND` — DTMF found**

11 DTMF/5-tone found.

<a id="field-bk4819-02-0-5"></a>
**Bits 10 · `SUBAUDIO_TAIL` — Sub-audio tail**

10 (CTCSS/CDCSS tail) also fired once in a while just before a 6.

<a id="field-bk4819-02-0-6"></a>
**Bits 9 · `CDCSS_LOST` — CDCSS lost**

9/8 CDCSS; 9 = the CDCSS code in [REG_08](reg-08.md) is no longer received; 7 / 9 come about 0.2-0.35 s after the tone or code goes away, also when the carrier drops.

<a id="field-bk4819-02-0-7"></a>
**Bits 8 · `CDCSS_FOUND` — CDCSS found**

8 = the CDCSS code in [REG_08](reg-08.md) is now received.

<a id="field-bk4819-02-0-8"></a>
**Bits 7 · `CTCSS_LOST` — CTCSS lost**

7/6 CTCSS; 7 = the CTCSS tone in [REG_07](reg-07.md) is no longer received; 7 / 9 come about 0.2-0.35 s after the tone or code goes away, also when the carrier drops.

<a id="field-bk4819-02-0-9"></a>
**Bits 6 · `CTCSS_FOUND` — CTCSS found**

6 = the CTCSS tone in [REG_07](reg-07.md) is now received.

<a id="field-bk4819-02-0-10"></a>
**Bits 5 · `VOX_RELEASED` — VOX released**

5/4 VOX; 5 = VOX released (after the hang time set in [REG_7A](reg-7A.md)).

<a id="field-bk4819-02-0-11"></a>
**Bits 4 · `VOX_ON` — VOX on**

5/4 VOX; 4 = VOX turned on.

<a id="field-bk4819-02-0-12"></a>
**Bits 3 · `SQ_CLOSED` — Squelch closed**

3/2 squelch; 3 = squelch closed.

<a id="field-bk4819-02-0-13"></a>
**Bits 2 · `SQ_OPENED` — Squelch opened**

3/2 squelch; 2 = squelch opened (carrier arrived).

<a id="field-bk4819-02-0-14"></a>
**Bits 1 · `FSK_RX_SYNC` — FSK RX sync**

1 FSK RX sync.

<a id="field-bk4819-02-0-15"></a>
**Bits 0 · `RESERVED0` — Reserved**

[REG_02](reg-02.md) is not in the per-bit read-back matrix.

---

[Previous: REG_01](reg-01.md) · [Next: REG_03](reg-03.md)
