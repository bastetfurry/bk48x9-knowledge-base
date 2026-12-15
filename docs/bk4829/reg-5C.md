# REG_5C — FSK packet options

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-5C.md) · [Differences](../differences.md)

**Reset:** `0x56F9`

**Notes**

Reset 0x56F9 on both chips: header byte 56, header on, CRC on. All 16 bits read-back as written on both chips. FSK_HEADER, FSK_CRC_EN: Measured on air with an SDR on the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) sending 16-byte frames at 1200 bit/s (other rates where stated), 3 rounds in different orders. FSK_HEADER, FSK_CRC_EN, FSK_HEADER_EN: Measured as a link in both directions between the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) at a strong signal, 32-byte frames, 1 frame per setting per round, 3 rounds in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`FSK_HEADER`](#field-bk4829-5C-0-0) | `rw` / `rw` | `0b01010110`<br>`0x56` | Header byte sent after the sync when bit 4 = 1 (reset 56). |
| `7`<br>`0x0080` | [`NO_EFFECT7`](#field-bk4829-5C-0-1) | `rw` / `rw` | `0b1`<br>`0x1` | No effect found on TX or RX frames. |
| `6`<br>`0x0040` | [`FSK_CRC_EN`](#field-bk4829-5C-0-2) | `rw` / `rw` | `0b1`<br>`0x1` | 1 = CRC-16/CCITT-FALSE after the payload (TX) and checked into [REG_0B&lt;4&gt;](reg-0B.md#field-bk4829-0B-1-6) (RX). |
| `5`<br>`0x0020` | [`NO_EFFECT5`](#field-bk4829-5C-0-3) | `rw` / `rw` | `0b1`<br>`0x1` | No effect found on TX or RX frames. |
| `4`<br>`0x0010` | [`FSK_HEADER_EN`](#field-bk4829-5C-0-4) | `rw` / `rw` | `0b1`<br>`0x1` | 1 = one header byte after the sync (TX sends [REG_5C&lt;15:8&gt;](reg-5C.md#field-bk4829-5C-0-0), RX drops it). |
| `3:2`<br>`0x000C` | [`NO_EFFECT3_2`](#field-bk4829-5C-0-5) | `rw` / `rw` | `0b10`<br>`0x2` | No effect found on TX or RX frames. |
| `1`<br>`0x0002` | [`FSK_RX_BYTE_WORDS`](#field-bk4829-5C-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | RX: 1 = one FIFO word per received byte, (new << 8) \| previous. |
| `0`<br>`0x0001` | [`NO_EFFECT0`](#field-bk4829-5C-0-7) | `rw` / `rw` | `0b1`<br>`0x1` | No effect found on TX or RX frames. |

<a id="field-bk4829-5C-0-0"></a>
**Bits 15:8 · `FSK_HEADER` — Header byte**

TX with bit 4 = 1: sent as one byte between the sync word and the payload, included in the CRC and scrambled with [REG_59&lt;13&gt;](reg-59.md#field-bk4829-59-0-2). RX with bit 4 = 1: one byte after the sync is dropped, whatever its value (no address filter); it is not delivered to the FIFO. Same on both chips. Conditions: see the layout notes.

<a id="field-bk4829-5C-0-1"></a>
**Bits 7 · `NO_EFFECT7` — No effect found (FSK TX and RX)**

No effect on the TX frame (bytes, timing, level) or on reception; not an address filter. Reset 1.

<a id="field-bk4829-5C-0-2"></a>
**Bits 6 · `FSK_CRC_EN` — CRC enable**

TX: two bytes after the payload, CRC-16/CCITT-FALSE (poly 1021, init 0xFFFF, no reflection) over the header (when bit 4 = 1) and the payload, high byte first; scrambled with [REG_59&lt;13&gt;](reg-59.md#field-bk4829-59-0-2) (computed before scrambling). RX: the two bytes after the payload are checked and not delivered to the FIFO ([REG_5D](reg-5D.md) counts the payload only): [REG_0B&lt;4&gt;](reg-0B.md#field-bk4829-0B-1-6) = 1 for a correct CRC, 0 for a wrong or missing one (both chips, 3 rounds). With RX bit 6 = 0 a sender's CRC bytes are ignored. Reset 1. Conditions: see the layout notes.

<a id="field-bk4829-5C-0-3"></a>
**Bits 5 · `NO_EFFECT5` — No effect found (FSK TX and RX)**

No effect on the TX frame (bytes, timing, level) or on reception; not an address filter. Reset 1.

<a id="field-bk4829-5C-0-4"></a>
**Bits 4 · `FSK_HEADER_EN` — Header enable**

Sender and receiver must agree: a header sent to a receiver with bit 4 = 0 arrives as the first data byte (payload shifted by one byte); a receiver with bit 4 = 1 and no header sent loses the first payload byte. Reset 1. Conditions: see the layout notes.

<a id="field-bk4829-5C-0-5"></a>
**Bits 3:2 · `NO_EFFECT3_2` — No effect found (FSK TX and RX)**

No effect on the TX frame or on reception; not an address filter. Reset 10.

<a id="field-bk4829-5C-0-6"></a>
**Bits 1 · `FSK_RX_BYTE_WORDS` — RX one word per byte**

RX with 1: frames sync, but the FIFO gets one word per received byte: (new byte << 8) | previous byte, the first word's low byte being the shift register before the payload (8A/8B after sync byte 45). Measured identical on both chips (3 rounds). TX: no effect. Reset 0. With 1 the last byte of a frame with an odd byte count also arrives (33-byte frames, both chips), which the word format loses ([REG_5F](reg-5F.md)).

<a id="field-bk4829-5C-0-7"></a>
**Bits 0 · `NO_EFFECT0` — No effect found (FSK TX and RX)**

No effect on the TX frame or on reception. Reset 1.

---

[Previous: REG_5B](reg-5B.md) · [Next: REG_5D](reg-5D.md)
