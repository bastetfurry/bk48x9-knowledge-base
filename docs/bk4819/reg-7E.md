# REG_7E — AGC fix and DC filters

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-7E.md) · [Differences](../differences.md)

**Reset:** `0x302E`

**Notes**

LEVEL_CODE_11_9, LEVEL_CODE_8_6: Under auto AGC [REG_7E&lt;11:6&gt;](reg-7E.md) reads a coarse level code: on the RT-890 in step with [REG_62&lt;15:8&gt;](reg-62.md#field-bk4819-62-0-0) (11:9: <=55 -> 3, 60-63 -> 2, 71-75 -> 1, >=86 -> 0; [REG_7E&lt;8:6&gt;](reg-7E.md#field-bk4819-7E-0-3) the same scale). On the UV-K5 V1 [REG_7E&lt;11:6&gt;](reg-7E.md) is live too ([REG_7E&lt;11:9&gt;](reg-7E.md#field-bk4819-7E-0-2) = 2 with no signal, 0-3 with carriers; [REG_7E&lt;8:6&gt;](reg-7E.md#field-bk4819-7E-0-3) 0-7), but one earlier run on another firmware build read 0: unresolved. On a UV-K5 V1 run (3/3): [REG_7E&lt;11:9&gt;](reg-7E.md#field-bk4819-7E-0-2) = 2 dark and 0 with a strong carrier; [REG_7E&lt;8:6&gt;](reg-7E.md#field-bk4819-7E-0-3) = 3/3/2 dark and 5 with a carrier. The full 0-3/0-7 range, the RT-890 mapping and the earlier other-build 0 were not re-tested.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`AGC_FIX_EN`](#field-bk4819-7E-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | AGC fix enable; 1 fixes the index in [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4819-7E-0-1), 0 is auto. |
| `14:12`<br>`0x7000` | [`AGC_INDEX`](#field-bk4819-7E-0-1) | `rw` / `rw` | `0b011`<br>`0x3` | AGC fixed index when 15 = 1; reads the live index when 15 = 0. |
| `11:9`<br>`0x0E00` | [`LEVEL_CODE_11_9`](#field-bk4819-7E-0-2) | `mixed` / `mixed` | `0b000`<br>`0x0` | Coarse level code under auto AGC; live on the UV-K5 V1. |
| `8:6`<br>`0x01C0` | [`LEVEL_CODE_8_6`](#field-bk4819-7E-0-3) | `mixed` / `mixed` | `0b000`<br>`0x0` | Coarse level code under auto AGC; live on the UV-K5 V1. |
| `5:3`<br>`0x0038` | [`TX_DC_FILTER`](#field-bk4819-7E-0-4) | `rw` / `rw` | `0b101`<br>`0x5` | TX DC filter bandwidth: 001 998 Hz, 010 495, 011 241, 100 107. |
| `2:0`<br>`0x0007` | [`DC_FILTER`](#field-bk4819-7E-0-5) | `rw` / `rw` | `0b110`<br>`0x6` | DC filter bandwidth for RX (000 = bypass, doc); no audible effect at 150 or 400 Hz with the 300 Hz high-pass off. |

<a id="field-bk4819-7E-0-0"></a>
**Bits 15 · `AGC_FIX_EN` — AGC fix enable**

15 = 1 fixes the AGC at index [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4819-7E-0-1) (reads back as written); 15 = 0 is auto, and then [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4819-7E-0-1) reads the live index. Gain order 3 > 2 > 1 > 0 > 7 > 6. Auto moves from 2-3 (weak) to 0 (strong) and settles within 0.1 s; its index and reading depend on the level history. A fixed index under-reads RSSI (fixed 3 caps RSSI at about 226).

<a id="field-bk4819-7E-0-1"></a>
**Bits 14:12 · `AGC_INDEX` — AGC fixed index**

15 = 1 fixes the AGC at index [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4819-7E-0-1) (reads back as written); 15 = 0 is auto, and then [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4819-7E-0-1) reads the live index

<a id="field-bk4819-7E-0-2"></a>
**Bits 11:9 · `LEVEL_CODE_11_9` — Level code readout**

Coarse level code under auto AGC; live on the UV-K5 V1. Conditions: see the layout notes.

<a id="field-bk4819-7E-0-3"></a>
**Bits 8:6 · `LEVEL_CODE_8_6` — Level code readout**

Coarse level code under auto AGC; live on the UV-K5 V1. Conditions: see the layout notes.

<a id="field-bk4819-7E-0-4"></a>
**Bits 5:3 · `TX_DC_FILTER` — TX DC filter bandwidth**

Mic-path first-order high-pass: 001 998 Hz, 010 495 Hz, 011 241 Hz, 100 107 Hz; 000 (bypass), 101 (firmware), 110, 111 have corners below 300 Hz.

<a id="field-bk4819-7E-0-5"></a>
**Bits 2:0 · `DC_FILTER` — RX DC filter bandwidth**

DC filter bandwidth for RX (000 = bypass, doc). No audible effect at 150 or 400 Hz for any code, even with the 300 Hz high-pass off.

---

[Previous: REG_7D](reg-7D.md) · [Next: REG_7F](reg-7F.md)
