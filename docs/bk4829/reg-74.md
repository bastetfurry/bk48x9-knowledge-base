# REG_74 — TX 3 kHz response coefficients a1, a2

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-74.md) · [Differences](../differences.md)

**Reset:** `0xF50B`

**Notes**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value 0xF50B. The filter law and f_s are not checked on this chip. One early BK4829 run saw no change in Tone1 with this register at 0x0000 (within 0.2 dB below 3.5 kHz), which suggests the tone generator joins after this stage.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`TX_3KHZ_A1`](#field-bk4829-74-1-0) | `rw` / `rw` | `0b11110101`<br>`0xF5` | Filter coefficient a1, signed byte / 64. |
| `7:0`<br>`0x00FF` | [`TX_3KHZ_A2`](#field-bk4829-74-1-1) | `rw` / `rw` | `0b00001011`<br>`0x0B` | Filter coefficient a2, signed byte / 64. |

<a id="field-bk4829-74-1-0"></a>
**Bits 15:8 · `TX_3KHZ_A1` — TX 3 kHz coefficient a1**

Not measured on the BK4829. First feedback coefficient a1 of the two-pole all-pole stage H(z) = 1 / (1 + a1 z^-1 + a2 z^-2). Two's-complement byte divided by 64 (range -2.0 to +1.98). 0xF50B gives a1 = -11/64. More negative a1 lifts the band, more positive a1 cuts it (with a2 = 0: 0xC000 about +12 dB at 1 kHz, 2000 and 4000 about -3.5 and -6 dB across the band). Conditions: see the layout notes.

<a id="field-bk4829-74-1-1"></a>
**Bits 7:0 · `TX_3KHZ_A2` — TX 3 kHz coefficient a2**

Not measured on the BK4829. Second feedback coefficient a2 of the same stage. Two's-complement byte divided by 64. 0xF50B gives a2 = 11/64 (poles at |z| about 0.415, unity gain at DC). With a1 = 0: 0x0020 about -3 dB flat, 0x00E0 a low-frequency lift (+5.7 dB at 425 Hz falling to -2 dB at 3.1 kHz). Keep a1 about -a2 for unity gain at DC. Conditions: see the layout notes.

---

[Previous: REG_73](reg-73.md) · [Next: REG_75](reg-75.md)
