# REG_67 — RSSI

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-67.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RSSI`](#field-bk4819-67-0-0) | `status` / `ignored` | `0b0000000000000000`<br>`0x0000` | RSSI; dBm about value/2 - 160; after the channel filter. |

<a id="field-bk4819-67-0-0"></a>
**Bits 15:0 · `RSSI`**

[REG_67](reg-67.md) RSSI (dBm about value/2 - 160, Beken doc). [REG_67](reg-67.md) is taken after the channel filter ([REG_43&lt;14:12&gt;](reg-43.md#field-bk4819-43-0-1)): a carrier moved out of the filter lowers it. It is not compensated for a fixed AGC gain (same carrier: 343 at index 0, 235 at index 3).

---

[Previous: REG_66](reg-66.md) · [Next: REG_68](reg-68.md)
