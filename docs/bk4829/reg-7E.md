# REG_7E — AGC fix and DC filters

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-7E.md) · [Differences](../differences.md)

**Reset:** `0x302E`

**Notes**

UNDOCUMENTED11_9, UNDOCUMENTED8_6: Storage, not status: [REG_7E&lt;11:6&gt;](reg-7E.md) hold what is written (0 in RX because the firmware writes 0).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`AGC_FIX_EN`](#field-bk4829-7E-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | AGC fix enable; as on the BK4819, but [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4829-7E-1-1) does not show the live index. |
| `14:12`<br>`0x7000` | [`AGC_INDEX`](#field-bk4829-7E-1-1) | `rw` / `rw` | `0b011`<br>`0x3` | AGC index; under auto it reads the written value, not the live index. |
| `11:9`<br>`0x0E00` | [`UNDOCUMENTED11_9`](#field-bk4829-7E-1-2) | `rw` / `rw` | `0b000`<br>`0x0` | Stored, not status; holds what is written. |
| `8:6`<br>`0x01C0` | [`UNDOCUMENTED8_6`](#field-bk4829-7E-1-3) | `rw` / `rw` | `0b000`<br>`0x0` | Stored, not status; holds what is written. |
| `5:3`<br>`0x0038` | [`TX_DC_FILTER`](#field-bk4829-7E-1-4) | `rw` / `rw` | `0b101`<br>`0x5` | TX DC filter bandwidth: 001 998 Hz, 010 495, 011 241, 100 107. |
| `2:0`<br>`0x0007` | `DC_FILTER` | `rw` / `rw` | `0b110`<br>`0x6` | Not measured; assumed as on the BK4819. |

<a id="field-bk4829-7E-1-0"></a>
**Bits 15 · `AGC_FIX_EN` — AGC fix enable**

As on the BK4819 for the fix: fixed index 3 caps RSSI at about 226; auto moves 3 -> 0 as the level rises. Unlike the BK4819, [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4829-7E-1-1) does not show the live index under auto AGC (it reads what was written; read the index from [REG_0F&lt;15:13&gt;](reg-0F.md#field-bk4829-0F-1-0) or [REG_20&lt;15:13&gt;](reg-20.md#field-bk4829-20-1-0)). After an overload at maximum gain the auto index can stay at a low value (RSSI reading +16 to +18). Every fixed index 0-7 takes effect ([REG_0F](reg-0F.md) and [REG_20](reg-20.md) follow); with one strong carrier the RSSI reading was 301, 284, 255, 227 at indices 0-3, about 310-319 at 4-6 and 325 at 7.

<a id="field-bk4829-7E-1-1"></a>
**Bits 14:12 · `AGC_INDEX` — AGC fixed index**

As on the BK4819 for the fix. Unlike the BK4819, [REG_7E&lt;14:12&gt;](reg-7E.md#field-bk4829-7E-1-1) does not show the live index under auto AGC (it reads what was written; read the index from [REG_0F&lt;15:13&gt;](reg-0F.md#field-bk4829-0F-1-0) or [REG_20&lt;15:13&gt;](reg-20.md#field-bk4829-20-1-0))

<a id="field-bk4829-7E-1-2"></a>
**Bits 11:9 · `UNDOCUMENTED11_9` — Undocumented**

Stored, not status; holds what is written. Conditions: see the layout notes.

<a id="field-bk4829-7E-1-3"></a>
**Bits 8:6 · `UNDOCUMENTED8_6` — Undocumented**

Stored, not status; holds what is written. Conditions: see the layout notes.

<a id="field-bk4829-7E-1-4"></a>
**Bits 5:3 · `TX_DC_FILTER` — TX DC filter bandwidth**

Not measured; assumed as on the BK4819.

---

[Previous: REG_7D](reg-7D.md) · [Next: REG_7F](reg-7F.md)
