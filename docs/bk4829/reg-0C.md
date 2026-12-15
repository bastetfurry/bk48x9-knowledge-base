# REG_0C — Status: sub-audio, VOX, squelch, interrupt

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-0C.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Measured in RX with no sub-audio set: Sub-audio at a strong signal (about -10 dBm): CTCSS_PHASE, CTC2, CTCSS_MATCH: Measured between a UV-K5 V1 (BK4819) and a UV-K1 (BK4829), each receiving the other at a strong signal, 3 rounds in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CDCSS_COMPLEMENT`](#field-bk4829-0C-1-0) | `status` / `ignored` | `0b0`<br>`0x0` | As on the BK4819; the BK4829 TX is inverted. |
| `14`<br>`0x4000` | [`CDCSS_MATCH`](#field-bk4829-0C-1-1) | `status` / `ignored` | `0b0`<br>`0x0` | As on the BK4819; the BK4829 TX is inverted. |
| `13:12`<br>`0x3000` | [`CTCSS_PHASE`](#field-bk4829-0C-1-2) | `status` / `ignored` | `0b00`<br>`0x0` | Received CTCSS phase shift: 01 = 120, 10 = 180, 11 = 240 degrees; latched. |
| `11`<br>`0x0800` | [`CTC2`](#field-bk4829-0C-1-3) | `status` / `ignored` | `0b0`<br>`0x0` | 1 = the CTC2 tail tone ([REG_07](reg-07.md) select 1) is received. |
| `10`<br>`0x0400` | [`CTCSS_MATCH`](#field-bk4829-0C-1-4) | `status` / `ignored` | `0b0`<br>`0x0` | CTCSS tone matches [REG_07](reg-07.md); changes with the signal and is mirrored in [REG_60](reg-60.md). |
| `9`<br>`0x0200` | [`STATUS9`](#field-bk4829-0C-1-5) | `status` / `ignored` | `0b0`<br>`0x0` | Undocumented status bit; reads 1 throughout. |
| `8`<br>`0x0100` | [`UNDOCUMENTED8`](#field-bk4829-0C-1-6) | `ro` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `7`<br>`0x0080` | `STATUS7` | `status` / `ignored` | `0b0`<br>`0x0` | No separate behaviour described. |
| `6:5`<br>`0x0060` | [`CONSTANT6_5`](#field-bk4829-0C-1-8) | `zero` / `ignored` | `0b00`<br>`0x0` | No function described; reset 0x0000. |
| `4`<br>`0x0010` | [`SUBAUDIO_MATCH`](#field-bk4829-0C-1-9) | `status` / `ignored` | `0b0`<br>`0x0` | Stays 0 on the BK4829. |
| `3`<br>`0x0008` | [`CONSTANT3`](#field-bk4829-0C-1-10) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `2`<br>`0x0004` | [`VOX_ACTIVE`](#field-bk4829-0C-1-11) | `status` / `ignored` | `0b0`<br>`0x0` | Assumed as on the BK4819; not measured. |
| `1`<br>`0x0002` | [`SQUELCH`](#field-bk4829-0C-1-12) | `status` / `ignored` | `0b0`<br>`0x0` | Chip squelch; follows [REG_78](reg-78.md)/[REG_4F](reg-4F.md)/[REG_4D](reg-4D.md)/[REG_4E](reg-4E.md) as on the BK4819. |
| `0`<br>`0x0001` | [`IRQ_PENDING`](#field-bk4829-0C-1-13) | `status` / `ignored` | `0b0`<br>`0x0` | Enabled interrupt pending until [REG_02](reg-02.md) is written; stays 1 if unserviced. |

<a id="field-bk4829-0C-1-0"></a>
**Bits 15 · `CDCSS_COMPLEMENT` — CDCSS complement match**

14 / 15 as on the BK4819 (received stream equals the [REG_08](reg-08.md) word / its complement; the BK4829's own TX is inverted, see [REG_51&lt;13&gt;](reg-51.md#field-bk4829-51-1-2)).

<a id="field-bk4829-0C-1-1"></a>
**Bits 14 · `CDCSS_MATCH` — CDCSS match**

14 / 15 as on the BK4819 (received stream equals the [REG_08](reg-08.md) word / its complement; the BK4829's own TX is inverted, see [REG_51&lt;13&gt;](reg-51.md#field-bk4829-51-1-2)).

<a id="field-bk4829-0C-1-2"></a>
**Bits 13:12 · `CTCSS_PHASE` — CTCSS phase shift**

Set when the received CTCSS tone (matching the [REG_07](reg-07.md) CTC1 setting) makes the phase jump that a sender produces on the 0-to-1 edge of its [REG_52&lt;15&gt;](reg-52.md#field-bk4829-52-1-0) with [REG_52&lt;14:13&gt;](reg-52.md#field-bk4829-52-1-1) = 01/10/11: the code reads 01 for 120, 10 for 180 and 11 for 240 degrees, on both chips as receiver and as sender, whether the receiver's own [REG_52&lt;15&gt;](reg-52.md#field-bk4829-52-1-0) is 0 or 1 (receiver setting held through the event, 3/3 rounds each). The code is latched and holds until the next shift. In an earlier run where the receiver changed its [REG_52](reg-52.md) between the event and the read, the BK4829 lost the flag; keep the receiver's settings unchanged while waiting for a shift. Conditions: see the layout notes.

<a id="field-bk4829-0C-1-3"></a>
**Bits 11 · `CTC2` — CTC2 (55 Hz)**

1 while the tone set as CTC2 in [REG_07](reg-07.md) (25391 / f) is received: 55 Hz and 67 Hz settings each flag only their own tone, in CTCSS and in CDCSS mode; an 88.5 Hz tone never sets it. Independent of the CTC1 match ([REG_0C&lt;10&gt;](reg-0C.md#field-bk4829-0C-1-4)). Conditions: see the layout notes.

<a id="field-bk4829-0C-1-4"></a>
**Bits 10 · `CTCSS_MATCH` — CTCSS match**

10 = 1 while the CTCSS tone matches [REG_07](reg-07.md) (91.5 / 100 Hz and a bare carrier not flagged). 10 and [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4829-0C-1-2) change with the signal and are mirrored in [REG_60](reg-60.md). In CDCSS mode it also flags a 134.4 Hz tone (the CDCSS end tail a sender makes with [REG_52](reg-52.md) = 0x828F, or a CTCSS 134.4 Hz tone), on both chips. Conditions: see the layout notes.

<a id="field-bk4829-0C-1-5"></a>
**Bits 9 · `STATUS9` — Undocumented status**

9 reads 1 throughout.

<a id="field-bk4829-0C-1-6"></a>
**Bits 8 · `UNDOCUMENTED8` — Undocumented status**

The read-back matrix lists the bits as read-only status.

<a id="field-bk4829-0C-1-8"></a>
**Bits 6:5 · `CONSTANT6_5` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-0C-1-9"></a>
**Bits 4 · `SUBAUDIO_MATCH` — Any sub-audio matches**

4 stays 0.

<a id="field-bk4829-0C-1-10"></a>
**Bits 3 · `CONSTANT3` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-0C-1-11"></a>
**Bits 2 · `VOX_ACTIVE` — VOX active**

Assumed as on the BK4819; not measured on this chip.

<a id="field-bk4829-0C-1-12"></a>
**Bits 1 · `SQUELCH` — Chip squelch**

1 is the chip squelch and follows [REG_78](reg-78.md)/[REG_4F](reg-4F.md)/[REG_4D](reg-4D.md)/[REG_4E](reg-4E.md) as on the BK4819 (measured): open thresholds only open it and close thresholds only close it, so with neither condition it keeps its state; with the firmware's thresholds it read 0 with no signal and 1 with every carrier tried (RSSI 193-302).

<a id="field-bk4829-0C-1-13"></a>
**Bits 0 · `IRQ_PENDING` — Interrupt pending**

0 = 1 while an enabled interrupt is pending, until [REG_02](reg-02.md) is written (it stays 1 if nobody services it).

---

[Previous: REG_0B](reg-0B.md) · [Next: REG_0D](reg-0D.md)
