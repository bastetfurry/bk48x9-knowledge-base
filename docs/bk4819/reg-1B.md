# REG_1B — Undocumented (Tone1 TX path bit 11)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-1B.md) · [Differences](../differences.md)

**Reset:** `0x2200`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4819-1B-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `14`<br>`0x4000` | [`UNDOCUMENTED14`](#field-bk4819-1B-0-1) | `mixed` / `mixed` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `13`<br>`0x2000` | [`UNDOCUMENTED13`](#field-bk4819-1B-0-2) | `ro` / `ignored` | `0b1`<br>`0x1` | No function described; reset 0x2200. |
| `12`<br>`0x1000` | [`UNDOCUMENTED12`](#field-bk4819-1B-0-3) | `mixed` / `mixed` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `11`<br>`0x0800` | [`TX_PATH_1B`](#field-bk4819-1B-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | Tone1 TX path bit; 1 removes the carrier on the BK4819 and has no TX effect on the BK4829. |
| `10`<br>`0x0400` | [`UNDOCUMENTED10`](#field-bk4819-1B-0-5) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `9`<br>`0x0200` | [`UNDOCUMENTED9`](#field-bk4819-1B-0-6) | `mixed` / `mixed` | `0b1`<br>`0x1` | No function described; reset 0x2200. |
| `8`<br>`0x0100` | [`UNDOCUMENTED8`](#field-bk4819-1B-0-7) | `ro` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `7`<br>`0x0080` | [`UNDOCUMENTED7`](#field-bk4819-1B-0-8) | `mixed` / `mixed` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `6`<br>`0x0040` | [`UNDOCUMENTED6`](#field-bk4819-1B-0-9) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `5`<br>`0x0020` | [`UNDOCUMENTED5`](#field-bk4819-1B-0-10) | `mixed` / `mixed` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `4`<br>`0x0010` | [`UNDOCUMENTED4`](#field-bk4819-1B-0-11) | `ro` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `3`<br>`0x0008` | [`UNDOCUMENTED3`](#field-bk4819-1B-0-12) | `mixed` / `mixed` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `2`<br>`0x0004` | [`UNDOCUMENTED2`](#field-bk4819-1B-0-13) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `1`<br>`0x0002` | [`UNDOCUMENTED1`](#field-bk4819-1B-0-14) | `mixed` / `mixed` | `0b0`<br>`0x0` | No function described; reset 0x2200. |
| `0`<br>`0x0001` | [`UNDOCUMENTED0`](#field-bk4819-1B-0-15) | `ro` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x2200. |

<a id="field-bk4819-1B-0-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-1B-0-1"></a>
**Bits 14 · `UNDOCUMENTED14` — Undocumented**

The read-back matrix lists the access as conditional; the condition is not documented.

<a id="field-bk4819-1B-0-2"></a>
**Bits 13 · `UNDOCUMENTED13` — Undocumented status**

The read-back matrix lists the bits as read-only status.

<a id="field-bk4819-1B-0-3"></a>
**Bits 12 · `UNDOCUMENTED12` — Undocumented**

The read-back matrix lists the access as conditional; the condition is not documented.

<a id="field-bk4819-1B-0-4"></a>
**Bits 11 · `TX_PATH_1B` — Tone1 TX path**

[REG_17](reg-17.md) reads 0 (not implemented); [REG_17&lt;0&gt;](reg-17.md#field-bk4819-17-0-1): no TX effect. [REG_1B&lt;11&gt;](reg-1B.md#field-bk4819-1B-0-4) = 1 leaves no carrier within 100 kHz in TX (UV-K5 V1, from 0x4391).

<a id="field-bk4819-1B-0-5"></a>
**Bits 10 · `UNDOCUMENTED10` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-1B-0-6"></a>
**Bits 9 · `UNDOCUMENTED9` — Undocumented**

The read-back matrix lists the access as conditional; the condition is not documented.

<a id="field-bk4819-1B-0-7"></a>
**Bits 8 · `UNDOCUMENTED8` — Undocumented status**

The read-back matrix lists the bits as read-only status.

<a id="field-bk4819-1B-0-8"></a>
**Bits 7 · `UNDOCUMENTED7` — Undocumented**

The read-back matrix lists the access as conditional; the condition is not documented.

<a id="field-bk4819-1B-0-9"></a>
**Bits 6 · `UNDOCUMENTED6` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-1B-0-10"></a>
**Bits 5 · `UNDOCUMENTED5` — Undocumented**

The read-back matrix lists the access as conditional; the condition is not documented.

<a id="field-bk4819-1B-0-11"></a>
**Bits 4 · `UNDOCUMENTED4` — Undocumented status**

The read-back matrix lists the bits as read-only status.

<a id="field-bk4819-1B-0-12"></a>
**Bits 3 · `UNDOCUMENTED3` — Undocumented**

The read-back matrix lists the access as conditional; the condition is not documented.

<a id="field-bk4819-1B-0-13"></a>
**Bits 2 · `UNDOCUMENTED2` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-1B-0-14"></a>
**Bits 1 · `UNDOCUMENTED1` — Undocumented**

The read-back matrix lists the access as conditional; the condition is not documented.

<a id="field-bk4819-1B-0-15"></a>
**Bits 0 · `UNDOCUMENTED0` — Undocumented status**

The read-back matrix lists the bits as read-only status.

---

[Previous: REG_1A](reg-1A.md) · [Next: REG_1C](reg-1C.md)
