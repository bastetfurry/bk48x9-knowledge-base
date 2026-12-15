# REG_0C — Status: sub-audio, VOX, squelch, interrupt

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-0C.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Measured (sub-audio at a strong signal, about -20 dBm): In RX with no sub-audio set it reads 0x0200 with no signal and 0x0202 with a carrier. CTCSS_PHASE, CTC2, CTCSS_MATCH: Measured between a UV-K5 V1 (BK4819) and a UV-K1 (BK4829), each receiving the other at a strong signal, 3 rounds in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CDCSS_COMPLEMENT`](#field-bk4819-0C-0-0) | `status` / `ignored` | `0b0`<br>`0x0` | CDCSS stream equals the complement of the [REG_08](reg-08.md) word. |
| `14`<br>`0x4000` | [`CDCSS_MATCH`](#field-bk4819-0C-0-1) | `status` / `ignored` | `0b0`<br>`0x0` | CDCSS stream equals the [REG_08](reg-08.md) word. |
| `13:12`<br>`0x3000` | [`CTCSS_PHASE`](#field-bk4819-0C-0-2) | `status` / `ignored` | `0b00`<br>`0x0` | Received CTCSS phase shift: 01 = 120, 10 = 180, 11 = 240 degrees; latched. |
| `11`<br>`0x0800` | [`CTC2`](#field-bk4819-0C-0-3) | `status` / `ignored` | `0b0`<br>`0x0` | 1 = the CTC2 tail tone ([REG_07](reg-07.md) select 1) is received. |
| `10`<br>`0x0400` | [`CTCSS_MATCH`](#field-bk4819-0C-0-4) | `status` / `ignored` | `0b0`<br>`0x0` | CTCSS tone matches [REG_07](reg-07.md). |
| `9`<br>`0x0200` | [`STATUS9`](#field-bk4819-0C-0-5) | `status` / `ignored` | `0b0`<br>`0x0` | Undocumented status bit (0 asleep, 1 awake); read 1 in the tested RX states. |
| `8`<br>`0x0100` | [`CONSTANT8`](#field-bk4819-0C-0-6) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `7`<br>`0x0080` | `STATUS7` | `status` / `ignored` | `0b0`<br>`0x0` | Undocumented status bit (0 asleep, 1 awake). |
| `6:5`<br>`0x0060` | [`CONSTANT6_5`](#field-bk4819-0C-0-8) | `zero` / `ignored` | `0b00`<br>`0x0` | No function described; reset 0x0000. |
| `4`<br>`0x0010` | [`SUBAUDIO_MATCH`](#field-bk4819-0C-0-9) | `status` / `ignored` | `0b0`<br>`0x0` | Any sub-audio matches; undocumented. |
| `3`<br>`0x0008` | [`CONSTANT3`](#field-bk4819-0C-0-10) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `2`<br>`0x0004` | [`VOX_ACTIVE`](#field-bk4819-0C-0-11) | `status` / `ignored` | `0b0`<br>`0x0` | VOX amplitude above about 17.6 × [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1) ([REG_64](reg-64.md) counts). |
| `1`<br>`0x0002` | [`SQUELCH`](#field-bk4819-0C-0-12) | `status` / `ignored` | `0b0`<br>`0x0` | Chip squelch; opens on RSSI/noise/glitch thresholds. |
| `0`<br>`0x0001` | [`IRQ_PENDING`](#field-bk4819-0C-0-13) | `status` / `ignored` | `0b0`<br>`0x0` | Enabled interrupt pending until [REG_02](reg-02.md) is written. |

<a id="field-bk4819-0C-0-0"></a>
**Bits 15 · `CDCSS_COMPLEMENT` — CDCSS complement match**

14 = 1 while the received CDCSS stream equals the [REG_08](reg-08.md) word (1 = frequency above the carrier), 15 = 1 while it equals the complement; another code sets neither.

<a id="field-bk4819-0C-0-1"></a>
**Bits 14 · `CDCSS_MATCH` — CDCSS match**

14 = 1 while the received CDCSS stream equals the [REG_08](reg-08.md) word (1 = frequency above the carrier), 15 = 1 while it equals the complement; another code sets neither.

<a id="field-bk4819-0C-0-2"></a>
**Bits 13:12 · `CTCSS_PHASE` — CTCSS phase shift**

Set when the received CTCSS tone (matching the [REG_07](reg-07.md) CTC1 setting) makes the phase jump that a sender produces on the 0-to-1 edge of its [REG_52&lt;15&gt;](reg-52.md#field-bk4819-52-0-0) with [REG_52&lt;14:13&gt;](reg-52.md#field-bk4819-52-0-1) = 01/10/11: the code reads 01 for 120, 10 for 180 and 11 for 240 degrees, on both chips as receiver and as sender, whether the receiver's own [REG_52&lt;15&gt;](reg-52.md#field-bk4819-52-0-0) is 0 or 1 (receiver setting held through the event, 3/3 rounds each). The code is latched and holds until the next shift. In an earlier run where the receiver changed its [REG_52](reg-52.md) between the event and the read, the BK4829 lost the flag; keep the receiver's settings unchanged while waiting for a shift. Conditions: see the layout notes.

<a id="field-bk4819-0C-0-3"></a>
**Bits 11 · `CTC2` — CTC2 (55 Hz)**

1 while the tone set as CTC2 in [REG_07](reg-07.md) (25391 / f) is received: 55 Hz and 67 Hz settings each flag only their own tone, in CTCSS and in CDCSS mode; an 88.5 Hz tone never sets it. Independent of the CTC1 match ([REG_0C&lt;10&gt;](reg-0C.md#field-bk4819-0C-0-4)). Conditions: see the layout notes.

<a id="field-bk4819-0C-0-4"></a>
**Bits 10 · `CTCSS_MATCH` — CTCSS match**

10 = 1 while the received CTCSS tone matches [REG_07](reg-07.md) (88.5 Hz set and received; 91.5 / 100 Hz and a bare carrier not flagged). In CDCSS mode it also flags a 134.4 Hz tone (the CDCSS end tail a sender makes with [REG_52](reg-52.md) = 0x828F, or a CTCSS 134.4 Hz tone), on both chips. Conditions: see the layout notes.

<a id="field-bk4819-0C-0-5"></a>
**Bits 9 · `STATUS9` — Undocumented status**

Undocumented status bit (0 asleep, 1 awake). It read 1 in the dark and with a strong carrier, 3/3. After one restart without [REG_30&lt;15&gt;](reg-30.md#field-bk4819-30-0-0) it read 0 once, so it is not established that it reads 1 in every RX state.

<a id="field-bk4819-0C-0-6"></a>
**Bits 8 · `CONSTANT8` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-0C-0-8"></a>
**Bits 6:5 · `CONSTANT6_5` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-0C-0-9"></a>
**Bits 4 · `SUBAUDIO_MATCH` — Any sub-audio matches**

4 (undocumented) = 1 while any sub-audio matches.

<a id="field-bk4819-0C-0-10"></a>
**Bits 3 · `CONSTANT3` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-0C-0-11"></a>
**Bits 2 · `VOX_ACTIVE` — VOX active**

1 while the VOX detector is on: it turns on when the voice amplitude ([REG_64](reg-64.md)) exceeds about 17.6 × [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1) (17.2-18.8 measured) and off below min([REG_79](reg-79.md), [REG_46](reg-46.md)) on the same scale, with the release delay of [REG_7A&lt;15:12&gt;](reg-7A.md#field-bk4819-7A-0-0). Needs [REG_31&lt;2&gt;](reg-31.md#field-bk4819-31-0-6) = 1. Factors read through [REG_64](reg-64.md) are biased by its lag; see [REG_46](reg-46.md) and [REG_79](reg-79.md).

<a id="field-bk4819-0C-0-12"></a>
**Bits 1 · `SQUELCH` — Chip squelch**

1 is the chip squelch: it opens when RSSI > [REG_78&lt;15:8&gt;](reg-78.md#field-bk4819-78-0-0), noise < [REG_4F&lt;6:0&gt;](reg-4F.md#field-bk4819-4F-0-3) and glitch <= [REG_4D&lt;7:0&gt;](reg-4D.md#field-bk4819-4D-0-1), and closes when one value crosses its close threshold ([REG_78&lt;7:0&gt;](reg-78.md#field-bk4819-78-0-1), [REG_4F&lt;14:8&gt;](reg-4F.md#field-bk4819-4F-0-1), [REG_4E&lt;7:0&gt;](reg-4E.md#field-bk4819-4E-0-4)); when an open and a close condition hold at the same time it opens.

<a id="field-bk4819-0C-0-13"></a>
**Bits 0 · `IRQ_PENDING` — Interrupt pending**

0 = 1 while an enabled interrupt is pending, until [REG_02](reg-02.md) is written.

---

[Previous: REG_0B](reg-0B.md) · [Next: REG_0D](reg-0D.md)
