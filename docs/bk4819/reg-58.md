# REG_58 — FSK modem mode

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-58.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

TX and RX codes differ because the fields describe different blocks. The TX code selects a modulator and framing: bit 15 = SAME framing, bits 14:13 the modulation (x0 NRZ, 01 tones at 1 × and 1.5 × the rate, or 3 × and 4 × in SAME framing, 11 tones at 0.5 × and 1 × the rate). The RX code selects a demodulator: bit 12 = NRZ or tone. On this chip bit 10 also selects the tone pair. Matching pairs: TX 000 / RX 000 (NRZ), TX 001 / RX 111 or 101 (FFSK 1200/1800), TX 011 / RX 100 or 110 (FFSK 1200/2400 at 2400 bit/s), TX 101 / RX 100 or 110 (SAME). One [REG_58](reg-58.md) value can carry both a TX and an RX code; the rate ([REG_72](reg-72.md)) is shared. FSK_TX_MODE, PREAMBLE_TYPE: Measured on air with an SDR on the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) sending 16-byte frames at 1200 bit/s (other rates where stated), 3 rounds in different orders. FSK_RX_MODE, PREAMBLE_TYPE: Measured as a link in both directions between the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) at a strong signal, 32-byte frames, 1 frame per setting per round, 3 rounds in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`FSK_TX_MODE`](#field-bk4819-58-0-0) | `rw` / `rw` | `0b000`<br>`0x0` | TX modulation and framing: 000/010 NRZ, 001 and 011 FFSK, 100/110 NRZ with SAME framing, 101 SAME, 111 unusable. |
| `12:10`<br>`0x1C00` | [`FSK_RX_MODE`](#field-bk4819-58-0-1) | `rw` / `rw` | `0b000`<br>`0x0` | RX demodulator: 0xx NRZ; 1xx tone (FFSK, SAME) with bit 10 = 1 for FFSK 1200/1800, 0 for FFSK 1200/2400 and SAME. |
| `9:8`<br>`0x0300` | [`FSK_RX_GAIN`](#field-bk4819-58-0-2) | `rw` / `rw` | `0b00`<br>`0x0` | Documented as FSK RX gain; no effect on reception found (full level and decode edge). |
| `7:6`<br>`0x00C0` | [`FSK_RX_SYNC_CTRL`](#field-bk4819-58-0-3) | `rw` / `rw` | `0b00`<br>`0x0` | RX sync detection: 11 (default) or 00 needed; 01 and 10 stop reception. No effect on TX. |
| `5:4`<br>`0x0030` | [`PREAMBLE_TYPE`](#field-bk4819-58-0-4) | `rw` / `rw` | `0b00`<br>`0x0` | TX preamble byte: 00 by sync byte 0 (AA if [REG_5A&lt;15&gt;](reg-5A.md) = 1, else 55), 01 AA, 10 55, 11 AA. No effect on RX. |
| `3:1`<br>`0x000E` | [`FSK_RX_LPF`](#field-bk4819-58-0-5) | `rw` / `rw` | `0b000`<br>`0x0` | RX low-pass before the slicer; must suit the mode (000 for 1200 NRZ, 100 for 2400 NRZ and FFSK 1200/2400). |
| `0`<br>`0x0001` | [`FSK_ENABLE`](#field-bk4819-58-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables the FSK modem; a next frame does not need it cleared and set again. |

<a id="field-bk4819-58-0-0"></a>
**Bits 15:13 · `FSK_TX_MODE` — FSK TX mode**

Bit rate = [REG_72](reg-72.md) / 10.32444 in every mode. 000 and 010: NRZ FSK, 1 = higher frequency, at 1200 and 2400 bit/s. 001: FFSK with tones at the bit rate and 1.5 × the bit rate (1200/1800 Hz at 1200 bit/s); at 2400 bit/s (2400/3600 Hz) no frame could be decoded. 011: FFSK with tones at half the bit rate and the bit rate (600/1200 Hz at 1200 bit/s, 1200/2400 Hz at 2400 bit/s). In both FFSK modes 1 = the lower tone. Bit 15 = 1 selects SAME framing: no preamble ([REG_59&lt;7:4&gt;](reg-59.md#field-bk4819-59-0-8) is ignored), the sync word sent 4 times, then the data. 100 and 110: NRZ with SAME framing. 101: SAME, tones at 3 × and 4 × the bit rate (1562.5/2083.3 Hz with [REG_72](reg-72.md) set for 520.83 bit/s), 1 = the lower tone, the reverse of the NOAA SAME convention (1 = 2083.3 Hz). 111: two tones near 2.55 and 3.0 kHz at 1200 bit/s; no frame decoded at 600, 1200 or 2400 bit/s with either tone polarity. Conditions: see the layout notes.

<a id="field-bk4819-58-0-1"></a>
**Bits 12:10 · `FSK_RX_MODE` — FSK RX mode**

Bit 12 selects the demodulator: 0 = NRZ, 1 = tone (FFSK, SAME). With bit 12 = 0, all of 000-011 receive NRZ 1200 and 2400 bit/s byte-exact and no tone mode. With bit 12 = 1, bit 10 selects the tone pair: 101 and 111 receive FFSK 1200/1800 (TX code 001, 1200 bit/s); 100 and 110 receive FFSK 1200/2400 (TX code 011 at 2400 bit/s) and SAME (TX code 101, 520.83 bit/s, [REG_58&lt;3:1&gt;](reg-58.md#field-bk4819-58-0-5) = 010, 3/3 synced each). Bit 11 had no effect. So the documented codes 000 (NRZ), 111 (FFSK 1200/1800) and 100 (FFSK 1200/2400) are right, but SAME is not received with 000: use 100. In SAME reception the receiver locks on one of the 4 sync copies and delivers the remaining copies as data words, so the length ([REG_5D](reg-5D.md)) must count them and software must strip them. Frequency window (largest offset between the two radios that still decodes, RT-890 receiving): FFSK within about ±200 Hz at FSK gain 0x43; at 0x7F every frame decoded at ±400 Hz and none at ±900 Hz, so the edge lies between 400 and 900 Hz; NRZ 2400 decoded at every offset up to ±900 Hz with [REG_58&lt;3:1&gt;](reg-58.md#field-bk4819-58-0-5) = 100, and at ±400 Hz but not ±900 Hz with 000 or 111. The AFC does not help. Near the sensitivity limit (an RT-890 sending one 112-byte frame per key-up, the same frames received by a UV-K1 at the same time, 24 rounds): at the RT-890 power step where the UV-K1 synced 21-23 of 24 per mode, the UV-K5 V1 synced 10 of 24 with NRZ 2400 (RX 000), 13 with FFSK 1200/1800 (111) and 7 with FFSK 1200/2400 (100, all 7 with garbage data); one step higher 20, 21 and 17 of 24, where the UV-K1 synced 24 of 24 in every mode. Both radios read about the same RSSI. This compares the two radios (board, antenna position and chip), not the bare chips. Conditions: see the layout notes.

<a id="field-bk4819-58-0-2"></a>
**Bits 9:8 · `FSK_RX_GAIN` — FSK RX gain**

Documented as FSK RX gain. At full level all four values decode every frame without errors. At the decode edge 01, 10 and 11 gave 3/6, 5/6 and 3/6 clean frames against 5/18 for 00, but the rounds disagree, so no gain or sensitivity change is established. No effect on TX. Measured on the UV-K5 V1 receiving NRZ 1200 bit/s, 112-byte frames ([REG_58](reg-58.md) otherwise 0x00C1) from a UV-K1, at full FSK level and with the sender's deviation 12 dB lower, 3 rounds in different orders.

<a id="field-bk4819-58-0-3"></a>
**Bits 7:6 · `FSK_RX_SYNC_CTRL` — FSK RX sync control (undocumented)**

RX: 01 and 10: no sync is found and no data arrives (0 of 3 frames at full level in two separate runs, 0 of 12 at the edge). 00: every frame at full level is clean, but at the decode edge sync is found in only 3 of 6 frames and none is clean (11: sync 17 of 18, 5 clean). Keep 11 for reception. TX: 00, 01, 10 and 11 send the same frame (bytes, timing, level). Measured on the UV-K5 V1 receiving NRZ 1200 bit/s frames from a UV-K1 (full level and 12 dB lower deviation, 3 rounds), and on air with an SDR (3 rounds). On the BK4829 the same bits have no effect found (field NO_EFFECT7_6 in its layout).

<a id="field-bk4819-58-0-4"></a>
**Bits 5:4 · `PREAMBLE_TYPE` — Preamble type**

TX: the preamble byte repeated [REG_59&lt;7:4&gt;](reg-59.md#field-bk4819-59-0-8) + 1 times: 00 = AA when the first sync bit ([REG_5A&lt;15&gt;](reg-5A.md)) is 1 and 55 when it is 0, so the alternation runs into the sync word; 01 = AA; 10 = 55; 11 = AA. RX: no effect; receivers with 01, 10 and 11 synced on AA preambles, and a 55 preamble was received with 11. Same on both chips. Conditions: see the layout notes. Link check: all four codes, with the receiver set to the same code or to 00, 24 of 24 frames byte-exact per chip as receiver (48 of 48 over both chips), 3 rounds.

<a id="field-bk4819-58-0-5"></a>
**Bits 3:1 · `FSK_RX_LPF` — FSK RX low-pass**

The NRZ RX low-pass before the slicer: 000 -3 dB about 1.0 kHz, 001 0.7, 010 = 011 0.5 (side lobe), 100 widest (the 2400 bit/s setting), 101 1.7, 110 = 111 1.2 kHz (side lobe); bit 1 acts only with bit 2 = 0; independent of the rate. It must suit the mode: NRZ 2400 needs 100 for a wide frequency window; FFSK fails with 010. Settings used without errors in the mode tests: 000 NRZ 1200, 100 NRZ 2400 and FFSK at 2400 bit/s, 001 FFSK 1200/1800, 010 SAME. TX is not affected. Other rates (32-byte NRZ frames from a BK4829, level 0x43; screening one frame per code, confirmation 3 rounds): 300 bit/s syncs and ends with RX finished with every code, but the last bit was wrong in 10 of 20 frames (screening 2 of 8, confirmation 7 of 9, follow-up 1 of 3) when the sender cleared [REG_59&lt;11&gt;](reg-59.md#field-bk4819-59-0-4) at [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0), and 0 of 3 with TX held 0.6 s longer: a sender effect ([REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0) on the BK4829). 600 bit/s: byte-exact with every code (one frame each). 4800 bit/s only with 100 (3 of 4 frames byte-exact; other codes no sync). 6000 bit/s with none (0 of 17 frames over all codes, and 0 of 6 more with 100), while an SDR decoded the same BK4829 frames (6 of 6, five with no bit error): the limit is in this receiver.

<a id="field-bk4819-58-0-6"></a>
**Bits 0 · `FSK_ENABLE` — FSK enable**

1 enables the modem for TX and RX ([REG_59&lt;11&gt;](reg-59.md#field-bk4819-59-0-4) / [REG_59&lt;12&gt;](reg-59.md#field-bk4819-59-0-3) start a frame). Write the other FSK registers, then [REG_58](reg-58.md) with bit 0 set, then [REG_59](reg-59.md). A second frame does not need the bit cleared and set: with [REG_58](reg-58.md) left at its mode word, a TX FIFO clear, pre-fill and [REG_59&lt;11&gt;](reg-59.md#field-bk4819-59-0-4) (after [REG_59&lt;11&gt;](reg-59.md#field-bk4819-59-0-4) was cleared at the end of the first frame), or an RX FIFO clear with [REG_59&lt;12&gt;](reg-59.md#field-bk4819-59-0-3), gave the second frame byte-exact, 3/3 per chip for TX and for RX, as did the full restart (32-byte frames, new payload each). Same on both chips. Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal, NRZ 1200 bit/s unless stated; the receiver (and the sender where stated) serviced [REG_0C&lt;0&gt;](reg-0C.md#field-bk4819-0C-0-13) in a tight loop (write [REG_02](reg-02.md), read [REG_02](reg-02.md)) with microsecond timestamps; 3 rounds in different orders.

---

[Previous: REG_57](reg-57.md) · [Next: REG_59](reg-59.md)
