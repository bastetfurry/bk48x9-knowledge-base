# REG_0F — AGC state (status)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-0F.md) · [Differences](../differences.md)

**Reset:** `0x6FDE`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`AGC_INDEX`](#field-bk4819-0F-0-0) | `status` / `ignored` | `0b011`<br>`0x3` | AGC index; read-only. |
| `12:10`<br>`0x1C00` | [`AGC_INDEX_COPY`](#field-bk4819-0F-0-1) | `status` / `ignored` | `0b011`<br>`0x3` | The 3-bit AGC index is repeated. |
| `9:0`<br>`0x03FF` | [`AGC_GAIN_WORD`](#field-bk4819-0F-0-2) | `status` / `ignored` | `0b1111011110`<br>`0x3DE` | Gain word of the selected AGC index. |

<a id="field-bk4819-0F-0-0"></a>
**Bits 15:13 · `AGC_INDEX` — AGC index**

Read-only: (AGC index << 13) | (index << 10) | the 10-bit gain word of that index ([REG_10](reg-10.md)-[REG_14](reg-14.md)); checked against the AGC table in use for indices 0-3. With auto AGC: index 3 with no signal, 2 at RSSI ~226, 0 above ~270 (UV-K5 V1).

<a id="field-bk4819-0F-0-1"></a>
**Bits 12:10 · `AGC_INDEX_COPY` — AGC index copy**

Read-only: (AGC index << 13) | (index << 10) | the 10-bit gain word of that index ([REG_10](reg-10.md)-[REG_14](reg-14.md)).

<a id="field-bk4819-0F-0-2"></a>
**Bits 9:0 · `AGC_GAIN_WORD` — AGC gain word in use**

checked against the AGC table in use for indices 0-3.

---

[Previous: REG_0E](reg-0E.md) · [Next: REG_10](reg-10.md)
