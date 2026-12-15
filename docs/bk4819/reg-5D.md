# REG_5D — FSK packet length

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-5D.md) · [Differences](../differences.md)

**Reset:** `0x0F00`

**Notes**

Reset 0x0F00 = 16 bytes. All 16 bits read-back as written on both chips. BK4829 quirk: if the total number of FIFO words written so far is odd, the next frame starts with one extra FIFO word, and the payload shifts by one word and is truncated to the length. The extra word equalled the value last written to [REG_59](reg-59.md) (the value written after the FIFO clear): 0x0068, 0x0078 when [REG_59](reg-59.md) was 0x0078, and 0x00F8 when [REG_59](reg-59.md) was 0x00F8, in every affected frame of three separate runs: keep every frame an even number of words. The BK4819 does not do this: in the same sequence of 5- and 6-byte frames, 0 of 12 frames sent after an odd word count had an extra word on the BK4819, 12 of 12 on the BK4829 (none after an even count), 3 rounds. A BK4829 receiver with its [REG_72](reg-72.md) below 0x2000 (793.5 bit/s) does not stop at this length (measured at 300-750 bit/s; 800 bit/s and above stop normally): it gives no RX-finished event and keeps delivering words after the payload ([REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2)); end such frames by word count.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`FSK_LEN_LO`](#field-bk4819-5D-0-0) | `rw` / `rw` | `0b00001111`<br>`0x0F` | Payload length minus 1, low 8 bits. |
| `7:5`<br>`0x00E0` | [`FSK_LEN_HI`](#field-bk4819-5D-0-1) | `rw` / `rw` | `0b000`<br>`0x0` | Payload length minus 1, high 3 bits (11 bits: 1-2048 bytes; even lengths measured to 2048). |
| `4:0`<br>`0x001F` | [`NO_EFFECT4_0`](#field-bk4819-5D-0-2) | `rw` / `rw` | `0b00000`<br>`0x00` | No effect found on the TX frame. |

<a id="field-bk4819-5D-0-0"></a>
**Bits 15:8 · `FSK_LEN_LO` — Payload length, low 8 bits**

Payload length in bytes minus 1, low 8 bits. The length counts the payload only: the header ([REG_5C&lt;4&gt;](reg-5C.md#field-bk4819-5C-0-4)) and the CRC ([REG_5C&lt;6&gt;](reg-5C.md#field-bk4819-5C-0-2)) are added by the chip; in SAME reception the extra sync copies count as data.

<a id="field-bk4819-5D-0-1"></a>
**Bits 7:5 · `FSK_LEN_HI` — Payload length, high 3 bits**

High 3 bits of the 11-bit length minus 1 (2048 bytes = [REG_5D](reg-5D.md) 0xFFE0). Measured as links between the chips in both directions, 3 rounds, TX refilled at [REG_02&lt;14&gt;](reg-02.md#field-bk4819-02-0-1), RX drained in a tight loop: every even-length frame byte-exact, 30 of 30 per direction: 128, 256, 300, 1024 and 2048 bytes with NRZ 1200; 300 and 2048 bytes with NRZ 2400 and FFSK 1200/1800; 2048 bytes with CRC and scrambler on ([REG_0B&lt;4&gt;](reg-0B.md#field-bk4819-0B-0-6) = 1 at the receiver). The 255-byte frame (3 per direction) arrived correct except its last byte: the last byte of an odd length is sent but does not reach the RX FIFO in word format; [REG_5C&lt;1&gt;](reg-5C.md#field-bk4819-5C-0-6) = 1 delivers it ([REG_5F](reg-5F.md)). Measured as a link between a UV-K1 (BK4829) and a UV-K5 V1 (BK4819) at 144.925 MHz, low power, strong signal.

<a id="field-bk4819-5D-0-2"></a>
**Bits 4:0 · `NO_EFFECT4_0` — No effect found (FSK TX frame)**

1F and 15 leave the TX frame unchanged (preamble, sync, payload, duration) on both chips. Measured on air with an SDR on the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) sending 16-byte frames at 1200 bit/s (other rates where stated), 3 rounds in different orders.

---

[Previous: REG_5C](reg-5C.md) · [Next: REG_5E](reg-5E.md)
