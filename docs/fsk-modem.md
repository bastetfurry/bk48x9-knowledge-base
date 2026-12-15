# FSK modem

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

Both chips contain a packet modem for three kinds of data signal:
- **NRZ FSK:** the data bits shift the FM carrier directly between two frequencies (NRZ = non-return-to-zero).
- **FFSK:** two audio tones keyed by the data, sent over FM. FFSK is "fast FSK", a form of audio FSK (AFSK), as used
  by MDC1200-style signalling.
- **SAME:** the Specific Area Message Encoding of NOAA weather radio, also two audio tones.

The modem frames data with a preamble, a sync word, an optional header byte and an optional CRC. It exchanges data with
the host through a FIFO. It shares the Tone2 tone generator with the audio path.

The modem's own registers are [REG_58](bk4819/reg-58.md) to [REG_5F](bk4819/reg-5F.md). Related registers: [REG_70](bk4819/reg-70.md) and [REG_72](bk4819/reg-72.md) (level and rate), [REG_3F](bk4819/reg-3F.md), [REG_02](bk4819/reg-02.md)
and [REG_0C](bk4819/reg-0C.md) (interrupts), and [REG_0B](bk4819/reg-0B.md) (status). This page describes how the parts work together; the register pages give
each field.

The results come from two kinds of test on a UV-K1 (BK4829) and a UV-K5 V1 (BK4819):
- frames sent by each chip, decoded from SDR captures;
- links between the two radios, each receiving the other's frames, with the received data, [REG_02](bk4819/reg-02.md) and [REG_0B](bk4819/reg-0B.md) checked.

The FIFO, event-timing, long-frame, rate and back-to-back results come from links in which each radio serviced the
modem in a tight loop (the interrupt service below) and time-stamped every event to the microsecond, at a strong
signal, NRZ 1200 bit/s unless stated, with 3 rounds in different orders. Results from a third radio, the RT-890
(BK4819), are marked as such. The sensitivity comparison used the RT-890 as a weak sender, with the UV-K1 and the
UV-K5 V1 receiving the same frames.

Notation used on this page:
- REG_XX<a:b> is a bit range of a register; hex values are written 0x…; "×" is multiplication.
- A word is one 16-bit FIFO entry, which carries two bytes.
- Mode codes such as 101 are the three bits of a [REG_58](bk4819/reg-58.md) mode field. "x" means "either value": 1xx = 100 to 111.
- "Byte-exact" means every payload byte received equals the byte sent, the last byte included.

## Data flow

**Transmit path,** in order:

| Stage | What it does | Registers |
|---|---|---|
| TX FIFO | 128 words, filled by the host | [REG_5F](bk4819/reg-5F.md); almost-empty threshold [REG_5E&lt;9:3&gt;](bk4819/reg-5E.md#field-bk4819-5E-0-1) |
| Preamble | ([REG_59&lt;7:4&gt;](bk4819/reg-59.md#field-bk4819-59-0-8) + 1) bytes of AA or 55 | [REG_59&lt;7:4&gt;](bk4819/reg-59.md#field-bk4819-59-0-8), [REG_58&lt;5:4&gt;](bk4819/reg-58.md#field-bk4819-58-0-4) |
| Sync word | 2 or 4 bytes | [REG_5A](bk4819/reg-5A.md), [REG_5B](bk4819/reg-5B.md), [REG_59&lt;3&gt;](bk4819/reg-59.md#field-bk4819-59-0-9) |
| Header | optional, one byte | [REG_5C&lt;15:8&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-0), [REG_5C&lt;4&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-4) |
| Payload | FIFO bytes, ([REG_5D](bk4819/reg-5D.md) + 1) bytes | [REG_5D](bk4819/reg-5D.md) |
| CRC | optional, two bytes | [REG_5C&lt;6&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-2) |
| Scrambler | header, payload and CRC only | [REG_59&lt;13&gt;](bk4819/reg-59.md#field-bk4819-59-0-2) |
| TX invert | every bit, preamble and sync included | [REG_59&lt;9&gt;](bk4819/reg-59.md#field-bk4819-59-0-6) |
| Modulator | NRZ, FFSK or SAME tones; bit rate | [REG_58&lt;15:13&gt;](bk4819/reg-58.md#field-bk4819-58-0-0), [REG_72](bk4819/reg-72.md) |
| Output | Tone2 path to the FM modulator | [REG_70&lt;6:0&gt;](bk4819/reg-70.md) (level), [REG_40](bk4819/reg-40.md) (deviation) |

**Receive path,** in order:

| Stage | What it does | Registers |
|---|---|---|
| FM demodulator | the received audio | |
| RX low-pass | filter before the demodulator | [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5) |
| Demodulator | NRZ slicer or tone demodulator | [REG_58&lt;12:10&gt;](bk4819/reg-58.md#field-bk4819-58-0-1) |
| RX invert | inverts the demodulated bits before the sync search; everything after it sees the inverted stream | [REG_59&lt;10&gt;](bk4819/reg-59.md#field-bk4819-59-0-5) |
| Sync search | compares the bit stream with the sync word; reports polarity | [REG_5A](bk4819/reg-5A.md), [REG_5B](bk4819/reg-5B.md), [REG_59&lt;3&gt;](bk4819/reg-59.md#field-bk4819-59-0-9); [REG_0B&lt;7:6&gt;](bk4819/reg-0B.md) |
| Descrambler | | [REG_59&lt;13&gt;](bk4819/reg-59.md#field-bk4819-59-0-2) |
| Header strip | drops one byte after the sync | [REG_5C&lt;4&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-4) |
| CRC check | result in [REG_0B&lt;4&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-6) (not on a BK4829 receiving with [REG_72](bk4819/reg-72.md) below 0x2000); the CRC bytes are not stored | [REG_5C&lt;6&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-2) |
| RX FIFO | 8 words, read by the host | [REG_5F](bk4819/reg-5F.md); almost-full threshold [REG_5E&lt;2:0&gt;](bk4819/reg-5E.md#field-bk4819-5E-0-2) |

**Events** ([REG_02](bk4819/reg-02.md) bits):

| Bit | Event | Measured behaviour (both chips unless stated) |
|---|---|---|
| [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) | TX done | once, at the end of the frame: 0.02-0.1 word time after the last payload word on the BK4829, 0.15-0.3 word time (2-4 ms at 1200 bit/s) on the BK4819. At 300 bit/s the BK4829 raises it before the last bit is fully sent (see "TX enable after the frame") |
| [REG_02&lt;14&gt;](bk4819/reg-02.md#field-bk4819-02-0-1) | TX FIFO almost empty | when a word is taken and the FIFO level falls to T; not when the FIFO is filled exactly to T |
| [REG_02&lt;13&gt;](bk4819/reg-02.md#field-bk4819-02-0-2) | RX done | at the end of the payload. The BK4829 does not raise it when its [REG_72](bk4819/reg-72.md) word is below 0x2000 (793.5 bit/s), and its receiver then runs on past the length (see "Bit rates") |
| [REG_02&lt;12&gt;](bk4819/reg-02.md#field-bk4819-02-0-3) | RX FIFO almost full | N word times after the sync, then every N words; it can repeat with no new word (see "Interrupt service") |
| [REG_02&lt;1&gt;](bk4819/reg-02.md#field-bk4819-02-0-14) | sync found | |

Each event is enabled by the same bit in [REG_3F](bk4819/reg-3F.md) and signalled by [REG_0C&lt;0&gt;](bk4819/reg-0C.md#field-bk4819-0C-0-13). With the service below, 14 and 15 follow
this meaning on both chips: in 282 BK4829 and 319 BK4819 frames of 1-2048 bytes, every [REG_02&lt;14&gt;](bk4819/reg-02.md#field-bk4819-02-0-1) came before the
single [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0).

## Register block

| Register | Content |
|---|---|
| [REG_58](bk4819/reg-58.md) | [REG_58&lt;15:13&gt;](bk4819/reg-58.md#field-bk4819-58-0-0) TX mode; [REG_58&lt;12:10&gt;](bk4819/reg-58.md#field-bk4819-58-0-1) RX mode; [REG_58&lt;9:8&gt;](bk4819/reg-58.md#field-bk4819-58-0-2) RX gain (no effect found); [REG_58&lt;7:6&gt;](bk4819/reg-58.md#field-bk4819-58-0-3) RX sync control on the BK4819; [REG_58&lt;5:4&gt;](bk4819/reg-58.md#field-bk4819-58-0-4) preamble type; [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5) RX low-pass; [REG_58&lt;0&gt;](bk4819/reg-58.md#field-bk4819-58-0-6) modem enable |
| [REG_59](bk4819/reg-59.md) | [REG_59&lt;15&gt;](bk4819/reg-59.md#field-bk4819-59-0-0) clear TX FIFO; [REG_59&lt;14&gt;](bk4819/reg-59.md#field-bk4819-59-0-1) clear RX FIFO; [REG_59&lt;13&gt;](bk4819/reg-59.md#field-bk4819-59-0-2) scrambler; [REG_59&lt;12&gt;](bk4819/reg-59.md#field-bk4819-59-0-3) RX enable; [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4) TX enable; [REG_59&lt;10&gt;](bk4819/reg-59.md#field-bk4819-59-0-5) RX invert; [REG_59&lt;9&gt;](bk4819/reg-59.md#field-bk4819-59-0-6) TX invert; [REG_59&lt;7:4&gt;](bk4819/reg-59.md#field-bk4819-59-0-8) preamble length; [REG_59&lt;3&gt;](bk4819/reg-59.md#field-bk4819-59-0-9) sync length; [REG_59&lt;2:0&gt;](bk4819/reg-59.md) TX test pattern |
| [REG_5A](bk4819/reg-5A.md), [REG_5B](bk4819/reg-5B.md) | sync bytes 0-1 and 2-3, sent in that order (default 85 CF AB 45) |
| [REG_5C](bk4819/reg-5C.md) | [REG_5C&lt;15:8&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-0) header byte; [REG_5C&lt;6&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-2) CRC enable; [REG_5C&lt;4&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-4) header enable; [REG_5C&lt;1&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-6) RX one-word-per-byte format. Reset 0x56F9: header byte 0x56, header enable set, CRC enable set |
| [REG_5D](bk4819/reg-5D.md) | payload length in bytes minus 1, 11 bits: low 8 bits in [REG_5D&lt;15:8&gt;](bk4819/reg-5D.md#field-bk4819-5D-0-0), high 3 bits in [REG_5D&lt;7:5&gt;](bk4819/reg-5D.md#field-bk4819-5D-0-1) (2048 bytes = 0xFFE0) |
| [REG_5E](bk4819/reg-5E.md) | FIFO thresholds in words: [REG_5E&lt;9:3&gt;](bk4819/reg-5E.md#field-bk4819-5E-0-1) TX almost-empty, [REG_5E&lt;2:0&gt;](bk4819/reg-5E.md#field-bk4819-5E-0-2) RX almost-full |
| [REG_5F](bk4819/reg-5F.md) | FIFO data port |
| [REG_72](bk4819/reg-72.md) | bit rate: [REG_72](bk4819/reg-72.md) = bit rate in bit/s × 10.32444. This is the same register that sets the Tone2 frequency. The word is 16 bits, so the highest rate is 65535 / 10.32444 ≈ 6347 bit/s; 9600 bit/s does not fit |
| [REG_70](bk4819/reg-70.md) | [REG_70&lt;7&gt;](bk4819/reg-70.md#field-bk4819-70-0-3) Tone2/FSK on; [REG_70&lt;6:0&gt;](bk4819/reg-70.md) level. The level follows the Tone2 gain law: level ∝ (32 + [REG_70&lt;4:0&gt;](bk4819/reg-70.md#field-bk4819-70-0-5)) × 2^[REG_70&lt;6:5&gt;](bk4819/reg-70.md#field-bk4819-70-0-4) |

All bits of [REG_58](bk4819/reg-58.md) to [REG_5E](bk4819/reg-5E.md) read back as written on both chips.

## Frame format

```
NRZ, FFSK framing: [preamble 1-16 bytes][sync 2 or 4 bytes][header 0 or 1 byte][payload 1-2048 bytes][CRC 0 or 2 bytes]
SAME framing:      [sync word × 4][header][payload][CRC]      (REG_58<15> = 1: no preamble)
```

- **Bit and byte order:** bits go on air MSB first. FIFO words are sent low byte first, so word 0x0123 is sent as
  bytes 23 01.
- **Preamble:** ([REG_59&lt;7:4&gt;](bk4819/reg-59.md#field-bk4819-59-0-8) + 1) bytes. The pattern is set by [REG_58&lt;5:4&gt;](bk4819/reg-58.md#field-bk4819-58-0-4):

  | [REG_58&lt;5:4&gt;](bk4819/reg-58.md#field-bk4819-58-0-4) | Preamble byte |
  |---|---|
  | 00 | AA if [REG_5A&lt;15&gt;](bk4819/reg-5A.md) = 1, else 55 |
  | 01 | AA |
  | 10 | 55 |
  | 11 | AA |

  The setting acts on TX only. In a link test, all four codes were received byte-exact with the receiver set to the
  same code or to 00: 24 of 24 frames per chip as receiver, 48 of 48 over both chips (3 rounds).
- **Sync:** [REG_5A&lt;15:8&gt;](bk4819/reg-5A.md#field-bk4819-5A-0-0), [REG_5A&lt;7:0&gt;](bk4819/reg-5A.md#field-bk4819-5A-0-1), then, with [REG_59&lt;3&gt;](bk4819/reg-59.md#field-bk4819-59-0-9) = 1, [REG_5B&lt;15:8&gt;](bk4819/reg-5B.md#field-bk4819-5B-0-0) and [REG_5B&lt;7:0&gt;](bk4819/reg-5B.md#field-bk4819-5B-0-1).
  - The receiver needs every sync byte in use to match: a 1-bit change in any byte stops sync.
  - Other sync words work as well as the default: 12 34 56 78 and 2D D4 7E 7E, with 2 and 4 bytes, were received
    byte-exact 3/3 on each chip.
  - Avoid sync words that look like the preamble or are constant: all 00, 55, AA or FF. Both chips report a sync
    with them but deliver misaligned data (2 of 24 such frames per chip came out right). With AA and FF the sync was
    mostly reported with the opposite polarity ([REG_0B&lt;6&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-4)).
- **Header:** with [REG_5C&lt;4&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-4) = 1, one byte [REG_5C&lt;15:8&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-0). The receiver drops one byte after the sync, whatever its
  value; there is no address filter.
- **CRC:** CRC-16/CCITT-FALSE (polynomial 0x1021, initial value 0xFFFF, no reflection) over the header and payload,
  high byte first.
- **Length:** [REG_5D](bk4819/reg-5D.md) counts the payload only. The chip adds the header and the CRC itself.
  - Even lengths work up to 2048 bytes on both chips, as sender and as receiver. In both directions, every even-length
    frame was byte-exact: 128, 256, 300, 1024 and 2048 bytes with NRZ 1200, 300 and 2048 bytes with NRZ 2400 and
    FFSK 1200/1800, and 2048 bytes with CRC and scrambler on ([REG_0B&lt;4&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-6) = 1 at the receiver); 30 of 30 frames per
    direction. These frames pass through the 128-word TX FIFO many times, refilled at [REG_02&lt;14&gt;](bk4819/reg-02.md#field-bk4819-02-0-1).
  - Odd lengths lose their last byte at the receiver (see "Odd byte counts" under Quirks). In the same test the six
    255-byte frames were correct except for that byte, so 60 of 66 frames were byte-exact overall.
- **Scrambler:** [REG_59&lt;13&gt;](bk4819/reg-59.md#field-bk4819-59-0-2) scrambles the header, payload and CRC.
  - It is the self-synchronising x^7 + x^4 + 1 scrambler: y[n] = x[n] ⊕ y[n−4] ⊕ y[n−7].
  - The CRC is computed before scrambling.
  - The scrambler starts as if the 7 preceding bits were 0011011 (oldest first).
  - Both ends must scramble, or about half the data bits come out wrong.
- **Invert:**
  - TX invert ([REG_59&lt;9&gt;](bk4819/reg-59.md#field-bk4819-59-0-6)) inverts every transmitted bit, preamble and sync included.
  - RX invert ([REG_59&lt;10&gt;](bk4819/reg-59.md#field-bk4819-59-0-5)) inverts the demodulated bits before the sync search.
  - With both bits equal, data arrive normally and [REG_0B&lt;7&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-3) is set.
  - With exactly one set, the sync is still found, but [REG_0B&lt;6&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-4) is set instead of [REG_0B&lt;7&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-3) and every data bit arrives
    inverted. This is the same on both chips.

## Modes

Bit rate = [REG_72](bk4819/reg-72.md) / 10.32444 in every mode.

The TX code is [REG_58&lt;15:13&gt;](bk4819/reg-58.md#field-bk4819-58-0-0). Its two parts do different jobs:
- [REG_58&lt;15&gt;](bk4819/reg-58.md) selects SAME framing.
- [REG_58&lt;14:13&gt;](bk4819/reg-58.md) selects the modulation:
  - x0 = NRZ;
  - 01 = tones at 1 × and 1.5 × the bit rate, or at 3 × and 4 × with [REG_58&lt;15&gt;](bk4819/reg-58.md) = 1 (SAME);
  - 11 = tones at 0.5 × and 1 × the bit rate.

| TX code | On air | Matching RX code | Notes |
|---|---|---|---|
| 000, 010 | NRZ FSK, 1 = higher frequency | any 0xx | 1200 and 2400 bit/s; RX low-pass [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5) = 000 at 1200 bit/s, 100 at 2400 bit/s; other rates: see "Bit rates" |
| 001 | FFSK, tones at 1 × and 1.5 × the bit rate, 1 = lower tone | BK4819: 111 or 101; BK4829: any 1xx | 1200/1800 Hz at 1200 bit/s, frames up to 2048 bytes; at 2400 bit/s (2400/3600 Hz) not decodable |
| 011 | FFSK, tones at 0.5 × and 1 × the bit rate, 1 = lower tone | BK4819: 100 or 110; BK4829: any 1xx | "FFSK 1200/2400" means [REG_72](bk4819/reg-72.md) set for 2400 bit/s; at 1200 bit/s (600/1200 Hz) no RX code decodes it |
| 100, 110 | NRZ in SAME framing (no preamble, sync word × 4) | no matching RX code tested | |
| 101 | SAME, tones at 3 × and 4 × the bit rate, 1 = lower tone | BK4819: 100 or 110; BK4829: any 1xx (unreliable) | 1562.5/2083.3 Hz at 520.83 bit/s; the bit polarity is the reverse of the NOAA SAME convention (1 = 2083.3 Hz); RX low-pass [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5) = 010 |
| 111 | two tones near 2.55 and 3.0 kHz | none | not decodable; do not use |

**Why the TX and RX codes differ.** They are not the same field read two ways: they select different blocks.
- The TX code ([REG_58&lt;15:13&gt;](bk4819/reg-58.md#field-bk4819-58-0-0)) picks a modulator and a framing, as above.
- The RX code ([REG_58&lt;12:10&gt;](bk4819/reg-58.md#field-bk4819-58-0-1)) picks a demodulator:
  - [REG_58&lt;12&gt;](bk4819/reg-58.md) = 0 selects the NRZ slicer, 1 the tone demodulator.
  - On the BK4819, [REG_58&lt;10&gt;](bk4819/reg-58.md) selects the tone pair: 1 for FFSK 1200/1800; 0 for FFSK 1200/2400 and SAME.
  - [REG_58&lt;11&gt;](bk4819/reg-58.md) had no effect on either chip.
  - The BK4829 receives both tone pairs with any 1xx code.

So the Beken RX codes 000 (NRZ), 111 (FFSK 1200/1800) and 100 (FFSK 1200/2400) are right. SAME, however, is received
with 100, not with the documented 000. Writing a TX code into the RX field gives no sync. One [REG_58](bk4819/reg-58.md) value carries both
codes, and [REG_72](bk4819/reg-72.md) sets the rate for both directions.

**Bit rates.** NRZ at rates other than 1200 and 2400 bit/s, tested with 32-byte frames at a strong signal, FSK level
[REG_70&lt;6:0&gt;](bk4819/reg-70.md) = 0x43, every RX low-pass code (one frame per code), then 3 rounds on the deciding settings. Each chip was
tested as receiver with the other chip sending.

| Rate (bit/s) | BK4819 receiving (BK4829 sending) | BK4829 receiving (BK4819 sending) |
|---|---|---|
| 300 | every low-pass code. The last bit was wrong in 16 of 34 frames in which the sender cleared TX enable at [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0), and in 0 of 43 with TX held on 1.9 ms to 0.6 s longer: a sender effect (see "TX enable after the frame") | payload byte-exact with every code, but no RX done (see below) |
| 450 | not tested | payload byte-exact, no RX done |
| 600 | byte-exact with every code | payload byte-exact with every code, but no RX done |
| 750 | not tested | payload byte-exact, no RX done |
| 800, 850, 900, 1050 | not tested | byte-exact, RX done |
| 1200, 2400 | see the table above | see the table above |
| 4800 | only with [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5) = 100 (3 of 4 frames byte-exact); no sync with the other codes | every code (3/3 for 000, 011 and 101; 100: 2 of 3, one missed sync) |
| 6000 | no code (0 of 23 frames) | rarely: 101 3 of 10, 100 1 of 4, 110 0 of 4, the others 0 of 1 |

- **No RX done on the BK4829 with [REG_72](bk4819/reg-72.md) below 0x2000 (793.5 bit/s).** At 300, 450, 600 and 750 bit/s the payload
  arrived byte-exact in all 40 frames, but [REG_02&lt;13&gt;](bk4819/reg-02.md#field-bk4819-02-0-2) never came; at 800 bit/s and above it came in every frame (15 of
  15 at 800-1200 bit/s in the same test). The boundary is the receiver's [REG_72](bk4819/reg-72.md) word: 0x1F00, 0x1FC0 and 0x1FFF gave
  no RX done (8 of 8 synced frames), 0x2000, 0x2040 and 0x2100 gave it (9 of 9), 3 rounds. With the sender at 0x2000
  and the receiver at 0x1FFF it did not come (3 of 3); the other way round it did (3 of 3). So one step of the
  receiver's word decides, at 0x2000 = 793.5 bit/s; the sender does not matter. 4800 bit/s (0xC195, bit 13 clear) has
  RX done, so it is the value, not bit 13. At 600 bit/s, CRC on (3 of 3) and 8- and 128-byte frames (3 of 3 each)
  changed nothing; with CRC on, [REG_0B&lt;4&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-6) read 0 at the end although the payload was correct (1200 bit/s CRC frames
  read 1), so the hardware CRC result is not available either. Why the receiver works this way is not known. Below
  0x2000 the receiver does not stop at the length: read on, it delivered further words after the payload (the
  unmodulated carrier and noise after the frame, mostly 0x0000) up to the test's limit of 48 extra words, 3 of 3 at
  600 bit/s. Left unread, the FIFO gives one more almost-full event 4 words after the payload and then none. A BK4819
  receiver ended the same frames normally. With [REG_72](bk4819/reg-72.md) below 0x2000, read the payload by word count ([REG_5D](bk4819/reg-5D.md)) and end
  the frame yourself.
- **6000 bit/s** is close to the [REG_72](bk4819/reg-72.md) ceiling. Both chips send it correctly: an SDR (FM discriminator and slicer)
  decoded all 6 BK4829 frames (5 with no bit error, 1 with one) and 5 of 6 BK4819 frames (0-1 bit errors; the sixth
  was not found), while the other chip synced on 0 of 6 and 1 of 6 of the same frames. So the limit at 6000 bit/s is
  in the receivers. Controls at 4800 bit/s: 3 of 3 byte-exact in both directions and on the SDR.
- Among these extra NRZ rate tests (300-1050, 4800 and 6000 bit/s), the RX low-pass code mattered only at 4800 bit/s
  on the BK4819. The mode requirements in the table above still apply.

**SAME reception:**
- The receiver locks on one of the four sync copies. The remaining copies arrive in the FIFO as data words.
- With the default sync bytes 85 CF AB 45, each copy fills two FIFO words, 0xCF85 then 0x45AB: the first byte received
  is the low byte of a word.
- Make [REG_5D](bk4819/reg-5D.md) long enough to hold these extra words, and strip them in software.
- The BK4819 synced 6/6 with RX codes 100 and 110.
- The BK4829 synced in only 7 of 12 frames over RX codes 100-111.

**Sensitivity.** An RT-890 (BK4819) sent one 112-byte frame per key-up at two power steps one step apart, near the
point where reception fails; the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) received every frame at the same time,
with the RX codes of the mode table; 24 rounds, the 6 cells in rotating order. Frames synced of 24:

| Mode | Lower step: UV-K5 V1 | Lower step: UV-K1 | Upper step: UV-K5 V1 | Upper step: UV-K1 |
|---|---|---|---|---|
| NRZ 2400 | 10 (5 clean) | 21 (14 clean) | 20 (20 clean) | 24 (21 clean) |
| FFSK 1200/1800 | 13 (6 clean) | 23 (15 clean) | 21 (17 clean) | 24 (24 clean) |
| FFSK 1200/2400 | 7 (none clean: garbage data) | 22 (15 clean) | 17 (11 clean) | 24 (22 clean) |

- At the lower step the UV-K1 synced more often in every mode (Fisher p ≤ 0.002), and in 41 frames it synced where the
  UV-K5 V1 did not, against 5 the other way.
- Both radios read about the same RSSI at these steps (medians: UV-K5 V1 188-200, UV-K1 186-203; both about 168 with
  no signal).
- Once synced, the UV-K5 V1 more often delivered garbage (a false sync), most of all in FFSK 1200/2400.
- This compares two radios (board, antenna position and chip together) at one geometry, not the bare chips. On an
  earlier day the UV-K1 alone had its edge one RT-890 step lower; the source drifts by about that much.

**Frequency window** (largest offset between the two radios that still decodes). Observed on the RT-890 (BK4819) as
receiver; the AFC does not help.
- **FFSK at FSK level [REG_70&lt;6:0&gt;](bk4819/reg-70.md) = 0x43:** within about ±200 Hz.
- **FFSK at level 0x7F:** offset grid 0, ±400 and ±900 Hz, with a suitable [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5). Every frame decoded at
  ±400 Hz and none at ±900 Hz, so the window edge lies between 400 and 900 Hz.
- **NRZ 2400 bit/s:**
  - with [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5) = 100, decoded at every offset up to ±900 Hz;
  - with 000 or 111, decoded at ±400 Hz but not at ±900 Hz.

## Sequences

Values used below:
- **P** = the [REG_59](bk4819/reg-59.md) base value: (preamble bytes − 1) << 4, plus 0x0008 for a 4-byte sync. Add 0x2000 for the
  scrambler, 0x0200 for TX invert, 0x0400 for RX invert.
- **N** = [REG_5E&lt;2:0&gt;](bk4819/reg-5E.md#field-bk4819-5E-0-2), the RX almost-full threshold in words (1-7).
- **T** = [REG_5E&lt;9:3&gt;](bk4819/reg-5E.md#field-bk4819-5E-0-1), the TX almost-empty threshold in words.

Init (both directions):
```
REG_58 = 0x0000
REG_72 = bit rate × 10.32444
REG_5A = 0x85CF; REG_5B = 0xAB45
REG_5C = 0x5625 (no header, CRC off) or 0x5665 (no header, CRC on)
REG_5D = ((len − 1) & 0xFF) << 8 | ((len − 1) >> 8) << 5        (len = payload bytes; 2048 bytes = 0xFFE0)
REG_5E = 0x3204                                                  (T = 64 words, N = 4 words)
REG_58 = mode word with bit 0 set     (e.g. 0x00C1 NRZ 1200, 0x00C9 NRZ 2400, 0x20C3 FFSK 1200/1800 TX, 0x1CC3 its RX)
```

TX:
```
REG_3F = 0xC000                      enable TX done and TX FIFO almost empty
REG_70 = 0x80 | level                level 0x43 used for NRZ, 0x7F for FFSK
REG_59 = P | 0x8000                  set the TX FIFO clear bit
REG_59 = P                           release it (the FIFO pointers are back at slot 0)
REG_5F × k (k ≤ 127 words)           pre-fill the FIFO. A frame that fits in the pre-fill needs no refill. When
                                     refilling, pre-fill more than T words: filled to exactly T, no REG_02<14> comes
REG_59 = P | 0x0800                  set TX enable: the frame starts
on REG_02<14>: write more words to REG_5F   (the FIFO level has fallen to T; at most 127 − T words fit)
on REG_02<15>: REG_59 = P            clear TX enable (at 300 bit/s on the BK4829, at least ~2 ms later; see below);
                                     then REG_58 = 0x0000 and REG_70 = 0 if no frame follows
```

RX:
```
REG_3F = 0x3002                      enable sync found, RX FIFO almost full, RX done
REG_59 = P | 0x4000                  set the RX FIFO clear bit
REG_59 = P | 0x1000                  release it and set RX enable in the same write: the receiver is armed
on REG_02<1>:  sync found; note the time
on REG_02<12>: read N words from REG_5F, but no more than the words due since the sync (see below)
on REG_02<13>: read the remaining words, up to the frame length; REG_0B<4> = CRC result (if REG_5C<6> = 1);
               REG_59 = P clears RX enable
```

With its [REG_72](bk4819/reg-72.md) below 0x2000 (793.5 bit/s) a BK4829 receiver does not raise [REG_02&lt;13&gt;](bk4819/reg-02.md#field-bk4819-02-0-2) (see "No RX done" under
"Bit rates"), so do not wait for it there; the sender's [REG_72](bk4819/reg-72.md) does not matter. Count the words read against
the payload length from [REG_5D](bk4819/reg-5D.md) (ceil(len / 2) words). When the last word is due (time since the sync ≥ word count ×
word time), read the words still in the FIFO, keeping to the time guard below, then clear RX enable yourself
([REG_59](bk4819/reg-59.md) = P). Do not read on: the receiver keeps delivering words after the payload. The hardware CRC result is not
available in such frames: [REG_0B&lt;4&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-6) read 0 although the payload was correct. Whether the CRC bytes can be read from
the FIFO for a software check was not tested.

**Next frame.** A second frame does not need the modem switched off and on ([REG_58&lt;0&gt;](bk4819/reg-58.md#field-bk4819-58-0-6)). These sequences gave the
second frame byte-exact on both chips, in both roles, with a new payload each time (32-byte frames, 3 rounds; 48 of 48
frames in the test, including the full restart below):
- **TX:**
  1. At [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0), clear [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4) ([REG_59](bk4819/reg-59.md) = P). At 300 bit/s on the BK4829, hold it set at least about 2 ms
     first (see "TX enable after the frame" under Quirks).
  2. Write [REG_5D](bk4819/reg-5D.md) (and [REG_5E](bk4819/reg-5E.md)) if they change. [REG_58](bk4819/reg-58.md) stays at its mode word.
  3. Clear the TX FIFO (P | 0x8000, then P).
  4. Pre-fill.
  5. Set [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4).
- **RX:**
  1. At [REG_02&lt;13&gt;](bk4819/reg-02.md#field-bk4819-02-0-2), clear [REG_59&lt;12&gt;](bk4819/reg-59.md#field-bk4819-59-0-3). On the BK4829 with [REG_72](bk4819/reg-72.md) below 0x2000, [REG_02&lt;13&gt;](bk4819/reg-02.md#field-bk4819-02-0-2) does not come: end the frame
     by word count and clear [REG_59&lt;12&gt;](bk4819/reg-59.md#field-bk4819-59-0-3) yourself, as in the RX sequence above (see "No RX done" under "Bit rates").
  2. Write [REG_5D](bk4819/reg-5D.md) (and [REG_5E](bk4819/reg-5E.md)) if they change.
  3. P | 0x4000, then P | 0x1000.

A full restart also works: clear [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4) or [REG_59&lt;12&gt;](bk4819/reg-59.md#field-bk4819-59-0-3), [REG_58](bk4819/reg-58.md) = 0x0000, write the frame registers, [REG_58](bk4819/reg-58.md) = mode
word, then continue as above. It is the safe choice when the mode, rate or sync settings change: the test kept those
settings, so changing them without a full restart was not tested.

**Interrupt service:**
- When [REG_0C&lt;0&gt;](bk4819/reg-0C.md#field-bk4819-0C-0-13) = 1, write [REG_02](bk4819/reg-02.md) = 0, then read [REG_02](bk4819/reg-02.md). Do this once per request.
- Only causes enabled in [REG_3F](bk4819/reg-3F.md) raise the request. Measured per bit on the BK4829.
- **[REG_02&lt;12&gt;](bk4819/reg-02.md#field-bk4819-02-0-3) can repeat.** On both chips a second almost-full request sometimes came within 2 ms of one that had just
  been serviced, with no new word in the FIFO: on the BK4819 in 3 of 4029 events (1.6 ms later), on the BK4829 1-2
  times in frames of 131-259 events (0.3-0.6 ms later). Reading N words on such a request reads stale data and shifts
  the rest of the frame. Without a guard, 2 of 24 frames in a timing test failed this way. Guard: at each request, read
  at most the words due since the sync (time since the sync divided by the word time, minus the words already read).
  With that guard every long frame was received. The guard needs a clock that matches the bit rate on the side that
  reads the FIFO. The UV-K1's own MCU clock, which timed the reads on the receiving radio, runs 0.78 % slow: with the
  nominal word time, the guard fell behind by more than the FIFO's spare words within a 1024-byte frame. Calibrated
  (0.9918 × the nominal word time on that radio), it held for 2048-byte frames.

**FIFO timing** (both chips the same):
- One word (16 bits) takes 13.3 ms at 1200 bit/s and 6.7 ms at 2400 bit/s.
- **TX:** [REG_02&lt;14&gt;](bk4819/reg-02.md#field-bk4819-02-0-1) comes when payload word (pre-fill − 1 − T) is taken from the FIFO, counting from 0: with 126
  words pre-filled, at word 125 − T, within 0.25 word time, for T = 16, 32, 63, 64 and 100. A FIFO filled to exactly T
  gives no event: 64 words pre-filled with T = 64 sent the frame with [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) only (3/3 per chip), while T = 63 gave
  the event at the first payload word.
- **RX:** the first [REG_02&lt;12&gt;](bk4819/reg-02.md#field-bk4819-02-0-3) comes N + 0.06 word times after the sync (N = 1, 2, 4, 7), then one every N words
  (± 0.03 word). With N = 7 the host has one word time to read; with N = 4, four word times (27 ms at 2400 bit/s).
- **TX done:** see the events table.

## Quirks

- **Odd byte counts.** In the normal RX format, the last byte of a frame with an odd byte count never reaches the RX
  FIFO, on both chips. The sender sends it, but the final word read returns the stale word from 8 reads earlier
  (frames of 31, 33, 253 and 255 bytes in four runs, both directions). With [REG_5C&lt;1&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-6) = 1 (one word per byte) the last
  byte arrives on both chips. Use even lengths, or that format.
- **Odd word counts (BK4829 as sender).**
  - The count that matters is the number of words written to [REG_5F](bk4819/reg-5F.md) since the controlling program started. The header
    byte and the CRC are generated by the chip and are not FIFO words.
  - When that count is odd before a frame, the frame starts with one extra word, and the payload shifts by one word and
    is truncated to the length.
  - In every affected frame of three separate runs, the extra word equalled the value written to [REG_59](bk4819/reg-59.md) after the FIFO
    clear: 0x0068, 0x0078 or 0x00F8, as [REG_59](bk4819/reg-59.md) was. Where it comes from inside the chip is not known.
  - In a sequence of 5- and 6-byte frames, the BK4829 added the word in 12 of 12 frames sent after an odd count and in
    none after an even count. The BK4819 never did (0 of 12 under the same sequence).
  - Keep the number of words written per frame even. That is ceil(payload bytes / 2), so a payload of 1-2 or 5-6 bytes
    needs padding to 3-4 or 7-8.
- **The FIFOs keep stale data.** A FIFO clear ([REG_59&lt;15&gt;](bk4819/reg-59.md#field-bk4819-59-0-0) or [REG_59&lt;14&gt;](bk4819/reg-59.md#field-bk4819-59-0-1)) sets the pointers back to slot 0; it does not
  erase the slots. What a FIFO does when the host is too slow differs between the chips:
  - **TX underrun, BK4819:** after the last word written, the chip repeats one word until the frame length is reached:
    the stale word in the slot at the write pointer, the next slot to be written. Its read pointer stops at the write
    pointer. Example: after a clear and 126 words, it repeated slot 126, left there by an earlier frame. Without a
    clear, both pointers continue from where they were.
  - **TX underrun, BK4829:** the TX FIFO is a 128-slot ring, and the read pointer does not stop. After the words written
    it sends the stale slots up to slot 127, then wraps to slot 0 and sends this frame's first words again, until the
    frame length is reached. Without a clear, the next frame starts at the old read position: after a 150-word frame,
    at slot 22, so the payload comes out rotated. Always clear the TX FIFO before a frame.
  - Both models were predicted and confirmed with a known word in every slot (3 frames per chip), and fit the other
    11 underrun frames per chip of the test.
  - **RX overrun, BK4819:** when the 8-word RX FIFO is full, new words are dropped. A 16-word frame that was not read
    left words 0-7; after 4 words were read at the first event, it held words 4-11.
  - **RX overrun, BK4829:** the RX FIFO is an 8-slot ring that overwrites unread words. A 16-word frame that was not
    read left words 8-15; after 4 words were read, the next 8 reads returned words 12, 13, 14, 15, 8, 9, 10, 11.
  - Neither chip reports an overrun: RX done still comes, and [REG_0B](bk4819/reg-0B.md) has no overflow flag. [REG_0B&lt;2&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-8) is 1 while unread
    words wait in the RX FIFO, on both chips, whether or not they overflowed (6-word frames set it too); reading the
    FIFO empty clears it.
  - Reading the RX FIFO past the received words returns stale data.
- **TX enable after the frame.**
  - The BK4819 stops modulating after the last bit.
  - In most frames the BK4829 kept modulating (scrambled zero bits when the scrambler is on) until [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4) or
    [REG_58&lt;0&gt;](bk4819/reg-58.md#field-bk4819-58-0-6) was cleared.
  - Clear [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4) at [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0). At 1200 bit/s, 0 of 102 BK4829 frames cleared this way lost a bit.
  - **Exception at 300 bit/s (BK4829 sending):** [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) comes before the last bit is fully sent. Clearing
    [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4) at once corrupted the last data bit at the receiver in 16 of 34 frames (10 of 20 in one test, 1 of 6
    and 5 of 8 in two timed tests). In the timed tests the hold after [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) was set by a timeout and measured per
    frame: 0.3-1.0 ms lost the last bit in 0 of 6 frames, 1.0-1.9 ms in 1 of 8 (at 1.17 ms), 1.9-4.3 ms in 0 of 16,
    5.6-42.1 ms in 0 of 24, and 0.6 s in 0 of 3. Short holds help, but only from about 2 ms on was the last bit
    always right: keep TX enabled at least about 2 ms after [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) at 300 bit/s. Clearing TX enable 0-2 ms before
    [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) came did not cut the frame further: at most the last bit was wrong (7 of 16 frames).
  - **BK4819 sending at 300 and 600 bit/s:** in the rate test [REG_59&lt;11&gt;](bk4819/reg-59.md#field-bk4819-59-0-4) was cleared at [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) in every frame, and
    the last word arrived correct at the BK4829 in 17 of 17 frames at 300 bit/s and 8 of 8 at 600 bit/s (the BK4829
    gave no RX done in these frames; see "Bit rates"). In a later comparison at 300 bit/s, cleared at once or held
    0.6 s, 0 of 6 frames each lost the last bit (one cleared frame had a single bit error in the 4th
    word, word 3 counted from 0, not in the last bit).
- **Header and CRC must match at both ends.**
  - A header sent to a receiver with [REG_5C&lt;4&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-4) = 0 becomes the first data byte.
  - A receiver with [REG_5C&lt;4&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-4) = 1 and no header sent loses the first payload byte.
  - With [REG_5C&lt;6&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-2) = 0, a sender's CRC bytes are ignored.
  - With [REG_5C&lt;6&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-2) = 1 and no CRC sent, [REG_0B&lt;4&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-6) = 0.
- **Reset value of [REG_5C](bk4819/reg-5C.md):** 0x56F9, meaning header byte 0x56, header enable [REG_5C&lt;4&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-4) set and CRC enable [REG_5C&lt;6&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-2) set
  (plus bits with no effect found). Write [REG_5C](bk4819/reg-5C.md) before use.
- **[REG_5C&lt;1&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-6) = 1** changes the RX FIFO format: one word per received byte, (new byte << 8) | previous byte. A word
  then arrives every 8 bits, twice as often as in the normal format.
- **[REG_59&lt;2&gt;](bk4819/reg-59.md#field-bk4819-59-0-10) = 1** replaces the TX payload with a constant: 0xFF with [REG_59&lt;1:0&gt;](bk4819/reg-59.md#field-bk4819-59-0-11) = 00, 0x55 with [REG_59&lt;1:0&gt;](bk4819/reg-59.md#field-bk4819-59-0-11) = 11.
- **Sync length.** With [REG_59&lt;3&gt;](bk4819/reg-59.md#field-bk4819-59-0-9) = 0, [REG_5B](bk4819/reg-5B.md) is neither sent nor checked.
  - A receiver set to 2 bytes accepts a 4-byte frame and delivers sync bytes 2-3 as the first data word (3/3 per chip).
  - A receiver set to 4 bytes ignores 2-byte frames (3/3 per chip).
- **TX level and deviation.**
  - The FSK level is the Tone2 level, [REG_70&lt;6:0&gt;](bk4819/reg-70.md). 0x43 was used for NRZ and 0x7F for FFSK.
  - [REG_40](bk4819/reg-40.md) (TX deviation) scales it. With a UV-K5 V1 sender, clean reception was lost between [REG_40](bk4819/reg-40.md) = 0x31D0 and
    0x30D0.
- **Tone2 and FSK share hardware.** They share the same tone generator and the same frequency register, [REG_72](bk4819/reg-72.md):
  [REG_72](bk4819/reg-72.md) holds the bit rate while the modem runs. So Tone2 cannot generate an audio tone of its own during FSK
  operation, and [REG_72](bk4819/reg-72.md) must be set again before Tone2 is used for audio afterwards.

## BK4819 vs BK4829

| Item | BK4819 | BK4829 |
|---|---|---|
| TX: every mode, preamble, sync, header, CRC, scrambler, invert, length | identical | identical |
| Frame length | even lengths to 2048 bytes as sender and receiver | the same |
| FIFO thresholds and event timing ([REG_5E](bk4819/reg-5E.md), [REG_02&lt;14&gt;](bk4819/reg-02.md#field-bk4819-02-0-1), [REG_02&lt;12&gt;](bk4819/reg-02.md#field-bk4819-02-0-3)) | identical | identical |
| RX tone pair | [REG_58&lt;10&gt;](bk4819/reg-58.md) selects: 1 = FFSK 1200/1800; 0 = FFSK 1200/2400 and SAME | any 1xx receives both pairs |
| [REG_58&lt;7:6&gt;](bk4819/reg-58.md#field-bk4819-58-0-3) in RX | 01 and 10 stop reception; 00 weak at the decode edge | no effect |
| NRZ rates received (strong signal) | 300-2400 bit/s; 4800 only with [REG_58&lt;3:1&gt;](bk4819/reg-58.md#field-bk4819-58-0-5) = 100; not 6000 (the sender's frames are fine) | 300-4800 bit/s with any low-pass code; 6000 rarely (the sender's frames are fine) |
| RX done with [REG_72](bk4819/reg-72.md) below 0x2000 (793.5 bit/s) | normal (300 and 600 bit/s tested) | missing when the receiver's [REG_72](bk4819/reg-72.md) is below 0x2000 (793.5 bit/s; payload correct, the receiver runs on past the length) |
| SAME RX | RX codes 100 and 110, 6/6 synced | RX codes 1xx, 7/12 synced |
| [REG_0B&lt;7:6&gt;](bk4819/reg-0B.md) | same meaning (expected / opposite sync polarity); set from the sync to the frame end | same meaning; held after the frame until the next sync |
| [REG_0B&lt;3:2&gt;](bk4819/reg-0B.md) | <2> RX FIFO not empty; <3> frame complete, set around RX done and cleared with <7> and <5> about 1 bit time later | <2> RX FIFO not empty; <3> frame complete (from RX done until RX enable is cleared) |
| [REG_0B&lt;5&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-5) | set about 1 bit time after the sync until the frame end (frame in progress), cleared with <7> | no function (reads constant) |
| Sensitivity (paired, RT-890 sender) | synced 7-13 of 24 at the step where the UV-K1 synced 21-23 | see the BK4819 column |
| [REG_0B&lt;4&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-6) CRC flag | pass/fail per frame (UV-K5 V1); holds while RX CRC is off | the same, but not reported with [REG_72](bk4819/reg-72.md) below 0x2000 (read 0 on correct 600 bit/s CRC frames) |
| [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) (TX done) | 2-4 ms after the last word at 1200 bit/s | within about 1 ms; before the last bit ends at 300 bit/s |
| After the last bit | stops modulating | in most frames keeps modulating until TX enable is cleared |
| TX underrun | repeats the stale word at the write pointer | replays the stale ring and wraps to slot 0 |
| RX overrun | drops new words (keeps the oldest 8) | overwrites (keeps the newest 8) |
| TX FIFO without a clear | the next frame is sent from the write position | the next frame starts at the old read position |
| Odd FIFO-word stray word | not seen (0 of 12) | yes (12 of 12) |
| Last byte of an odd-length frame (normal RX format) | lost | lost |
| [REG_5E](bk4819/reg-5E.md) reset | 0x3204 | 0x3044 |

The [REG_0B](bk4819/reg-0B.md) differences were measured with [REG_0B](bk4819/reg-0B.md) read during the frame and after it, with the receiver still enabled.

## Open questions

- **[REG_58&lt;9:8&gt;](bk4819/reg-58.md#field-bk4819-58-0-2).** Documented as RX gain, but no effect was found on either chip, at full level or at the decode edge.
- **TX mode 111.** The tones and framing are not understood, and no frame was decodable.
- **TX test pattern.** [REG_59&lt;2:0&gt;](bk4819/reg-59.md) = 101 and 110 were not tested.
- **SAME reception on the BK4829.** It synced in only 7 of 12 frames. No setting that makes it reliable was found.
- **Unused [REG_5C](bk4819/reg-5C.md) bits.** [REG_5C&lt;7&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-1), [REG_5C&lt;5&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-3), [REG_5C&lt;3:2&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-5) and [REG_5C&lt;0&gt;](bk4819/reg-5C.md#field-bk4819-5C-0-7): no effect found on TX or RX.
- **[REG_0B&lt;4&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-6) on the RT-890.** The CRC flag read 1 after frames without a CRC there. It works per frame on the
  UV-K5 V1. Not resolved.
- **BK4829 RX below 0x2000.** The condition is known (the receiver's [REG_72](bk4819/reg-72.md) word below 0x2000) but not why; nothing
  else tested (length, CRC) changed it.
- **BK4819 [REG_0B&lt;7&gt;](bk4819/reg-0B.md#field-bk4819-0B-0-3), <5> and <3> after un-drained frames.** In drained frames the three bits clear about 1 bit
  time after RX done; in frames that left words in the RX FIFO they were still set at 0.8 bit time in 24 of 30.
  Whether the unread FIFO keeps them set, or the difference is chance in the read timing, was not tested (one read
  time, round-2 data only).
- **BK4819 early TX done.** In one 254-byte frame the BK4819 raised [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0) instead of [REG_02&lt;14&gt;](bk4819/reg-02.md#field-bk4819-02-0-1) at the first
  almost-empty point, and the frame ended there. It did not recur in 100 repeats (60 of them the same frame and
  refill), about 1 in 420 BK4819 TX frames in all. A misread of [REG_02](bk4819/reg-02.md) (0x8000 for 0x4000) is possible but not
  shown: 6,000 read-backs of fixed values over the radio's serial link had no error.
- **BK4819 sensitivity, chip or radio.** The UV-K5 V1 needed about one RT-890 power step more than the UV-K1 at one
  geometry. Whether the chip, the board or the antenna position makes the difference was not separated.
