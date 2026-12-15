# REG_5A — FSK sync bytes 0-1

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-5A.md) · [Differences](../differences.md)

**Reset:** `0x85CF`

**Notes**

Sync bytes 0 and 1. Bytes 2 and 3 are in [REG_5B](reg-5B.md). On air the default 4-byte sync is 85 CF AB 45. RX: every byte in use must match: a 1-bit change in any of the 4 bytes on the receiver stops sync (3/3 for each byte, both chips). Non-default sync words work: 12 34 56 78 and 2D D4 7E 7E, 2- and 4-byte, 3/3 on each chip as receiver. Sync words made of the preamble pattern or constant bits (all 00, 55, AA or FF) give false syncs: both chips flag sync but deliver misaligned data (2 of 24 such frames per chip byte-exact), and with AA and FF the sync is mostly flagged with opposite polarity ([REG_0B&lt;6&gt;](reg-0B.md#field-bk4829-0B-1-4)). A 2-byte receiver accepts a 4-byte frame and delivers sync bytes 2-3 as the first word; a 4-byte receiver ignores 2-byte frames (3/3 each, both chips).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`SYNC_BYTE0`](#field-bk4829-5A-0-0) | `rw` / `rw` | `0b10000101`<br>`0x85` | First sync byte sent (reset 85). |
| `7:0`<br>`0x00FF` | [`SYNC_BYTE1`](#field-bk4829-5A-0-1) | `rw` / `rw` | `0b11001111`<br>`0xCF` | Second sync byte sent (reset CF). |

<a id="field-bk4829-5A-0-0"></a>
**Bits 15:8 · `SYNC_BYTE0` — Sync byte 0**

Sent first, MSB first. Its MSB also sets the preamble pattern when [REG_58&lt;5:4&gt;](reg-58.md#field-bk4829-58-1-4) = 00 (85 gives AA, 05 gives 55). Measured on air with an SDR on the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) sending 16-byte frames at 1200 bit/s (other rates where stated), 3 rounds in different orders. Conditions: see the layout notes.

<a id="field-bk4829-5A-0-1"></a>
**Bits 7:0 · `SYNC_BYTE1` — Sync byte 1**

Sent second. Used with both sync lengths. Conditions: see the layout notes.

---

[Previous: REG_59](reg-59.md) · [Next: REG_5B](reg-5B.md)
