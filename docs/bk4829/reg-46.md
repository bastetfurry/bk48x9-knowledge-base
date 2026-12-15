# REG_46 — VOX on threshold

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-46.md) · [Differences](../differences.md)

**Reset:** `0xA050`

**Notes**

Not measured on the BK4829 (its mic path could not be measured). Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:11`<br>`0xF800` | [`UNDOCUMENTED15_11`](#field-bk4829-46-1-0) | `rw` / `rw` | `0b10100`<br>`0x14` | No measured function; reset 10100. |
| `10:0`<br>`0x07FF` | [`VOX_ON_THRESHOLD`](#field-bk4829-46-1-1) | `rw` / `rw` | `0b00001010000`<br>`0x050` | VOX turns on when [REG_64](reg-64.md) exceeds about 17.6 × this value; reset 0x050. |

<a id="field-bk4829-46-1-0"></a>
**Bits 15:11 · `UNDOCUMENTED15_11` — Undocumented**

Not measured on the BK4829 (its mic path could not be measured). Not described by Beken. Hold writes. No measured effect: VOX trips and releases at the same levels (within 12 %) with [REG_46&lt;15:11&gt;](reg-46.md#field-bk4829-46-1-0) = 00000, 00100, 01000, 10000, 10100 (reset), 10101, 10110 and 11100. Conditions: see the layout notes.

<a id="field-bk4829-46-1-1"></a>
**Bits 10:0 · `VOX_ON_THRESHOLD` — VOX on threshold**

Not measured on the BK4829 (its mic path could not be measured). Voice amplitude threshold for VOX on, proportional: VOX trips at [REG_64](reg-64.md) of about 17.6 × this value (17.2-18.8 for 0x20 and 0x40, from up and down level ramps; 0x10 18.4-20.3). Reset 0x50 = [REG_64](reg-64.md) of about 1400; on the UV-K5 V1 a 1 kHz mic tone at -10 dBFS gives [REG_64](reg-64.md) about 0x2D0-0x300 (720-770). This value is also the upper limit of the off threshold (see [REG_79](reg-79.md)). Conditions: see the layout notes.

---

[Previous: REG_45](reg-45.md) · [Next: REG_47](reg-47.md)
