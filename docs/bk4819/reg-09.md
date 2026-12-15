# REG_09 — DTMF / SelCall coefficient table (write port)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-09.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

TABLE_ENTRY, TABLE_COEFF: [REG_09&lt;15:12&gt;](reg-09.md#field-bk4819-09-0-0) = entry, [REG_09&lt;7:0&gt;](reg-09.md#field-bk4819-09-0-2) = coefficient = round(128 cos(2 pi f / f_s)) as a signed byte, f_s about 8.45 kHz.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`TABLE_ENTRY`](#field-bk4819-09-0-0) | `zero` / `port` | `0b0000`<br>`0x0` | Table entry index 0-15 on a write-only port. |
| `11:8`<br>`0x0F00` | [`RESERVED11_8`](#field-bk4819-09-0-1) | `zero` / `ignored` | `0b0000`<br>`0x0` | No function described; reset 0x0000. |
| `7:0`<br>`0x00FF` | [`TABLE_COEFF`](#field-bk4819-09-0-2) | `zero` / `port` | `0b00000000`<br>`0x00` | Table coefficient value; firmware writes 16 DTMF/SelCall codes. |

<a id="field-bk4819-09-0-0"></a>
**Bits 15:12 · `TABLE_ENTRY` — Coefficient table entry**

Write port into a 16-entry table, write-only (reads 0). Conditions: see the layout notes.

<a id="field-bk4819-09-0-1"></a>
**Bits 11:8 · `RESERVED11_8` — Reserved**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-09-0-2"></a>
**Bits 7:0 · `TABLE_COEFF` — Coefficient value**

Write port into a 16-entry table, write-only (reads 0). Entries 0-7 = the eight DTMF tones (697-1633 Hz), 8-15 = their second harmonics, used to reject talk-off (a symbol is rejected if a 2nd-harmonic entry sees energy). The firmware writes a coefficient for each of the 16 DTMF/SelCall entries. Conditions: see the layout notes.

---

[Previous: REG_08](reg-08.md) · [Next: REG_0A](reg-0A.md)
