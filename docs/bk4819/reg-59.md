# REG_59 — FSK control

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-59.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

All 16 bits read-back as written on both chips. Bits 15:3 match the Beken register list; bits 2:0 are undocumented. SCRAMBLE, TX_EN, TX_INVERT, NO_EFFECT8, PREAMBLE_LEN, SYNC_LEN, TX_PATTERN, TX_PATTERN_SEL: Measured on air with an SDR on the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) sending 16-byte frames at 1200 bit/s (other rates where stated), 3 rounds in different orders. SCRAMBLE, NO_EFFECT8, PREAMBLE_LEN, SYNC_LEN: Measured as a link in both directions between the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) at a strong signal, 32-byte frames, 1 frame per setting per round, 3 rounds in different orders.

**Usage**

TX: [REG_59](reg-59.md) = P | 0x8000, then P, fill [REG_5F](reg-5F.md) (at most 127 words), then P | 0x0800; at [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) write P. RX: [REG_59](reg-59.md) = P | 0x4000, then P | 0x1000; drain [REG_5F](reg-5F.md) at [REG_02&lt;12&gt;](reg-02.md#field-bk4819-02-0-3) and [REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2), then write P. P = (preamble bytes - 1) << 4 | 0x0008 for a 4-byte sync, plus bits 13, 10, 9 as needed.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`TX_FIFO_CLR`](#field-bk4819-59-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | 1 clears the TX FIFO; set and clear it before filling. |
| `14`<br>`0x4000` | [`RX_FIFO_CLR`](#field-bk4819-59-0-1) | `rw` / `rw` | `0b0`<br>`0x0` | 1 clears the RX FIFO; set and clear it before arming RX. |
| `13`<br>`0x2000` | [`SCRAMBLE`](#field-bk4819-59-0-2) | `rw` / `rw` | `0b0`<br>`0x0` | 1 scrambles header, payload and CRC (x^7 + x^4 + 1, self-synchronising). |
| `12`<br>`0x1000` | [`RX_EN`](#field-bk4819-59-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | 1 arms the receiver: sync search, then the frame into the RX FIFO. |
| `11`<br>`0x0800` | [`TX_EN`](#field-bk4819-59-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | 1 starts sending the frame; clear it after [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) (BK4829 at 300 bit/s: at least about 2 ms later). |
| `10`<br>`0x0400` | [`RX_INVERT`](#field-bk4819-59-0-5) | `rw` / `rw` | `0b0`<br>`0x0` | 1 inverts the received bit stream (sync search and data). |
| `9`<br>`0x0200` | [`TX_INVERT`](#field-bk4819-59-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | 1 inverts every transmitted bit: preamble, sync and data. |
| `8`<br>`0x0100` | [`NO_EFFECT8`](#field-bk4819-59-0-7) | `rw` / `rw` | `0b0`<br>`0x0` | No effect found on TX or RX. |
| `7:4`<br>`0x00F0` | [`PREAMBLE_LEN`](#field-bk4819-59-0-8) | `rw` / `rw` | `0b0000`<br>`0x0` | Preamble length in bytes minus 1 (1-16 bytes). |
| `3`<br>`0x0008` | [`SYNC_LEN`](#field-bk4819-59-0-9) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = 4-byte sync ([REG_5A](reg-5A.md) then [REG_5B](reg-5B.md)), 0 = 2-byte sync ([REG_5A](reg-5A.md) only). |
| `2`<br>`0x0004` | [`TX_PATTERN`](#field-bk4819-59-0-10) | `rw` / `rw` | `0b0`<br>`0x0` | TX: 1 replaces the payload with a constant byte (FF, or 55 with bits 1:0 = 11). |
| `1:0`<br>`0x0003` | [`TX_PATTERN_SEL`](#field-bk4819-59-0-11) | `rw` / `rw` | `0b00`<br>`0x0` | Selects the TX test pattern with bit 2; alone no effect. |

<a id="field-bk4819-59-0-0"></a>
**Bits 15 · `TX_FIFO_CLR` — Clear TX FIFO**

1 clears the TX FIFO. Every TX frame here wrote [REG_59](reg-59.md) with bit 15 set, then without it, then the FIFO words, then bit 11. On the BK4829, if the total number of FIFO words written is odd, the next frame starts with an extra word equal to the [REG_59](reg-59.md) value written after the clear (see [REG_5D](reg-5D.md)): keep frames an even number of words. The clear resets the FIFO pointers to slot 0 but does not erase the slots (what an underrun then sends: [REG_5F](reg-5F.md)).

<a id="field-bk4819-59-0-1"></a>
**Bits 14 · `RX_FIFO_CLR` — Clear RX FIFO**

1 clears the RX FIFO. Every RX frame here wrote [REG_59](reg-59.md) with bit 14 set, then with bit 12 set (bit 14 clear).

<a id="field-bk4819-59-0-2"></a>
**Bits 13 · `SCRAMBLE` — Scrambler enable**

1 = self-synchronising scrambler y[n] = x[n] XOR y[n-4] XOR y[n-7] over everything after the sync word: header, payload and CRC. Preamble and sync are sent in clear. The CRC is computed on the unscrambled header and payload. The scrambler starts as if the 7 bits before the first scrambled bit were 0,0,1,1,0,1,1 (oldest first), so a zero payload is sent as 8F E1 DE 59 20 44 C5 D6 C1 9A 9C F6 85 5F 4A 37. Both ends must agree: with only one end scrambling, the sync is found but about half the data bits are wrong. Identical on both chips. Conditions: see the layout notes.

<a id="field-bk4819-59-0-3"></a>
**Bits 12 · `RX_EN` — RX enable**

1 (with [REG_58&lt;0&gt;](reg-58.md#field-bk4819-58-0-6) = 1) starts the sync search; the frame then goes into the RX FIFO and [REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2) marks its end. Clear it and set it again (after an RX FIFO clear) for the next frame.

<a id="field-bk4819-59-0-4"></a>
**Bits 11 · `TX_EN` — TX enable**

1 sends preamble, sync, header, the FIFO words and the CRC; [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) marks the end. Clear it before the next frame. After the last bit the BK4819 stops modulating; the BK4829 in most frames kept modulating (scrambled zero bits with bit 13 on) until bit 11 or [REG_58&lt;0&gt;](reg-58.md#field-bk4819-58-0-6) was cleared: clear bit 11 at [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) (exception below). Conditions: see the layout notes. At 300 bit/s the BK4829 raises [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) before the last bit is fully sent: clearing bit 11 at [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) corrupted the last data bit at a BK4819 receiver in 10 of 20 frames (screening 2 of 8, confirmation 7 of 9, follow-up 1 of 3); holding it 0.6 s longer, 0 of 3. At 1200 bit/s, 0 of 102 frames cleared at [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) had that error. In timed tests (6 and 8 rounds, 32-byte frames) bit 11 was held for a set time after [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0): no hold lost the last bit in 6 of 14 frames; holds of 0.3-1.0 ms, 0 of 6; 1.0-1.9 ms, 1 of 8 (at 1.17 ms); 1.9-4.3 ms, 0 of 16; 5.6-42.1 ms, 0 of 24. At 300 bit/s keep bit 11 set at least about 2 ms after [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0). Cleared 0-2 ms before [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) came, the frame still ended with at most the last bit wrong (7 of 16). The BK4819 sending at 300 bit/s lost no last bit with bit 11 cleared at [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) (0 of 6; one frame had one bit error in the 4th word, word 3 counted from 0, not in the last bit) or held 0.6 s longer (0 of 6).

<a id="field-bk4819-59-0-5"></a>
**Bits 10 · `RX_INVERT` — RX invert**

1 inverts the received bits. With TX invert (bit 9) and RX invert equal, frames are received normally; with one of them set, the sync is still found but with the opposite polarity ([REG_0B&lt;6&gt;](reg-0B.md#field-bk4819-0B-0-4) instead of [REG_0B&lt;7&gt;](reg-0B.md#field-bk4819-0B-0-3), both chips) and every data bit arrives inverted.

<a id="field-bk4819-59-0-6"></a>
**Bits 9 · `TX_INVERT` — TX invert**

1 inverts the whole transmitted bit stream, preamble and sync included. Same on both chips. Conditions: see the layout notes.

<a id="field-bk4819-59-0-7"></a>
**Bits 8 · `NO_EFFECT8` — No effect found (FSK TX and RX)**

1: the transmitted frame is unchanged (bytes, timing, level), and reception is unchanged. Same on both chips. Conditions: see the layout notes.

<a id="field-bk4819-59-0-8"></a>
**Bits 7:4 · `PREAMBLE_LEN` — Preamble length**

TX preamble = value + 1 bytes of the [REG_58&lt;5:4&gt;](reg-58.md#field-bk4819-58-0-4) pattern: 0 = 1 byte, 6 = 7, 15 = 16 (measured). Not used in SAME framing ([REG_58&lt;15&gt;](reg-58.md) = 1): no preamble is sent. RX: no effect; a receiver set to 1 byte received 7-byte preambles, and 1-byte preambles were received by the BK4819 (3/3) and the BK4829 (2/3). Conditions: see the layout notes.

<a id="field-bk4819-59-0-9"></a>
**Bits 3 · `SYNC_LEN` — Sync length**

1 = 4 sync bytes, sent [REG_5A&lt;15:8&gt;](reg-5A.md#field-bk4819-5A-0-0), [REG_5A&lt;7:0&gt;](reg-5A.md#field-bk4819-5A-0-1), [REG_5B&lt;15:8&gt;](reg-5B.md#field-bk4819-5B-0-0), [REG_5B&lt;7:0&gt;](reg-5B.md#field-bk4819-5B-0-1); 0 = 2 bytes, [REG_5A](reg-5A.md) only. RX must match: a 4-byte receiver never syncs on a 2-byte frame; a 2-byte receiver syncs on the first two bytes of a 4-byte frame and delivers bytes 2-3 as the first data word. In SAME framing with 0, the BK4819 sent three 4-byte copies and one 2-byte copy, the BK4829 four 4-byte copies. Conditions: see the layout notes.

<a id="field-bk4819-59-0-10"></a>
**Bits 2 · `TX_PATTERN` — TX test pattern**

TX: 1 replaces every payload byte with a constant: FF with bits 1:0 = 00, 55 with bits 1:0 = 11 (01 and 10 not tested); preamble and sync are unchanged. RX: 111 has no effect on reception. Same on both chips. Conditions: see the layout notes.

<a id="field-bk4819-59-0-11"></a>
**Bits 1:0 · `TX_PATTERN_SEL` — TX test pattern select**

With bit 2 = 0: no effect on TX (each bit alone) or RX (111 together). With bit 2 = 1: 00 = FF, 11 = 55. Conditions: see the layout notes.

---

[Previous: REG_58](reg-58.md) · [Next: REG_5A](reg-5A.md)
