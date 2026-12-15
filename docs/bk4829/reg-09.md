# REG_09 — DTMF / SelCall coefficient table (write port)

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-09.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`TABLE_ENTRY`](#field-bk4829-09-1-0) | `zero` / `port` | `0b0000`<br>`0x0` | Table entry index 0-15 on a write-only port. |
| `11:8`<br>`0x0F00` | [`RESERVED11_8`](#field-bk4829-09-1-1) | `none` / `none` | `0b0000`<br>`0x0` | No function described; reset 0x0000; no matrix access. |
| `7:0`<br>`0x00FF` | [`TABLE_COEFF`](#field-bk4829-09-1-2) | `zero` / `port` | `0b00000000`<br>`0x00` | Table coefficient value; firmware writes 16 DTMF/SelCall codes. |

<a id="field-bk4829-09-1-0"></a>
**Bits 15:12 · `TABLE_ENTRY` — Coefficient table entry**

Write port, as on the BK4819 (it does not hold writes). The coefficient law and the talk-off entries work the same way.

<a id="field-bk4829-09-1-1"></a>
**Bits 11:8 · `RESERVED11_8` — Reserved**

The read-back matrix does not list this register.

<a id="field-bk4829-09-1-2"></a>
**Bits 7:0 · `TABLE_COEFF` — Coefficient value**

Write port, as on the BK4819 (it does not hold writes). The coefficient law and the talk-off entries work the same way: with entry 0 = 116 instead of 111 (baseline), the window that detects symbol 1 moves from 680-720 Hz to 580-600/620 Hz (f_s 8.44-8.6 kHz by the cos law). With entry 8 = 80, symbol 1 is rejected while 4 and 2 are still detected.

---

[Previous: REG_08](reg-08.md) · [Next: REG_0A](reg-0A.md)
