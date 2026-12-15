# REG_75 — RX 3 kHz response coefficients a1, a2

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-75.md) · [Differences](../differences.md)

**Reset:** `0xF50B`

**Notes**

Not fully measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value 0xF50B. The filter law and f_s are not checked on this chip. A limited 1 kHz check (0x0000 vs 0xF50B) showed only about -0.1 to -0.2 dB, 3/3, consistent with the near-flat BK4819 behavior at 1 kHz. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value 0xF50B; see the layout notes for the limited 1 kHz check.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`RX_3KHZ_A1`](#field-bk4829-75-1-0) | `rw` / `rw` | `0b11110101`<br>`0xF5` | Filter coefficient a1, signed byte / 64. |
| `7:0`<br>`0x00FF` | [`RX_3KHZ_A2`](#field-bk4829-75-1-1) | `rw` / `rw` | `0b00001011`<br>`0x0B` | Filter coefficient a2, signed byte / 64. |

<a id="field-bk4829-75-1-0"></a>
**Bits 15:8 · `RX_3KHZ_A1` — RX 3 kHz coefficient a1**

Not fully measured on the BK4829. First feedback coefficient a1 of the two-pole all-pole stage H(z) = 1 / (1 + a1 z^-1 + a2 z^-2). Two's-complement byte divided by 64 (range -2.0 to +1.98). 0xF50B gives a1 = -11/64. Conditions: see the layout notes.

<a id="field-bk4829-75-1-1"></a>
**Bits 7:0 · `RX_3KHZ_A2` — RX 3 kHz coefficient a2**

Not fully measured on the BK4829. Second feedback coefficient a2 of the same stage. Two's-complement byte divided by 64. 0xF50B gives a2 = 11/64 (poles at |z| about 0.415). Keep a1 about -a2 for unity gain at DC. Conditions: see the layout notes.

---

[Previous: REG_74](reg-74.md) · [Next: REG_76](reg-76.md)
