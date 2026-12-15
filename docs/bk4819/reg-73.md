# REG_73 — AFC control

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-73.md) · [Differences](../differences.md)

**Reset:** `0x4682`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`UNDOCUMENTED15_14`](#field-bk4819-73-0-0) | `rw` / `rw` | `0b01`<br>`0x1` | No function described; reset 0x4682. |
| `13:11`<br>`0x3800` | [`AFC_RANGE`](#field-bk4819-73-0-1) | `rw` / `rw` | `0b000`<br>`0x0` | AFC range; ratio codes and the AFC settle/rate behaviour. |
| `10:8`<br>`0x0700` | [`AFC_RATE`](#field-bk4819-73-0-2) | `rw` / `rw` | `0b110`<br>`0x6` | AFC rate: 10 = 0 x12, 9 = 0 x4, 8 = 1 x1/2. |
| `7:5`<br>`0x00E0` | [`UNDOCUMENTED7_5`](#field-bk4819-73-0-3) | `rw` / `rw` | `0b100`<br>`0x4` | No function described; reset 0x4682. |
| `4`<br>`0x0010` | [`AFC_DIS`](#field-bk4819-73-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | 1 disables the AFC; [REG_6D](reg-6D.md) then reads 0. |
| `3:1`<br>`0x000E` | [`UNDOCUMENTED3_1`](#field-bk4819-73-0-5) | `rw` / `rw` | `0b001`<br>`0x1` | No function described; reset 0x4682. |
| `0`<br>`0x0001` | [`AFC_SETTLE`](#field-bk4819-73-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = AFC settles within 0.5-1.5 s; 0 = the correction only ramps. |

<a id="field-bk4819-73-0-0"></a>
**Bits 15:14 · `UNDOCUMENTED15_14` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-73-0-1"></a>
**Bits 13:11 · `AFC_RANGE` — AFC range**

4 = 1 disables the AFC ([REG_6D](reg-6D.md) then reads 0). The AFC acts before the baseband taps (AF modes 4/5). 0 = 1: the AFC settles within 0.5-1.5 s and corrects the demodulator; 0 = 0 (firmware setting 0x4682, baseline): the correction only ramps (about 14 counts/s per kHz of offset) and holds a settled value; it follows only while the squelch is open. Rate: 10 = 0 x12, 9 = 0 x4, 8 = 1 x1/2; [REG_73&lt;13:11&gt;](reg-73.md#field-bk4819-73-0-1) = 3 x1/3, 7 about x1/15.

<a id="field-bk4819-73-0-2"></a>
**Bits 10:8 · `AFC_RATE` — AFC rate**

Rate: 10 = 0 x12, 9 = 0 x4, 8 = 1 x1/2

<a id="field-bk4819-73-0-3"></a>
**Bits 7:5 · `UNDOCUMENTED7_5` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-73-0-4"></a>
**Bits 4 · `AFC_DIS` — AFC disable**

4 = 1 disables the AFC ([REG_6D](reg-6D.md) then reads 0). The AFC acts before the baseband taps (AF modes 4/5).

<a id="field-bk4819-73-0-5"></a>
**Bits 3:1 · `UNDOCUMENTED3_1` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-73-0-6"></a>
**Bits 0 · `AFC_SETTLE` — AFC settle enable**

0 = 1: the AFC settles within 0.5-1.5 s and corrects the demodulator; 0 = 0 (firmware setting 0x4682, baseline): the correction only ramps (about 14 counts/s per kHz of offset) and holds a settled value; it follows only while the squelch is open

---

[Previous: REG_72](reg-72.md) · [Next: REG_74](reg-74.md)
