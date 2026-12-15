# REG_6D — AFC value

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-6D.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`AFC_VALUE`](#field-bk4819-6D-0-0) | `status` / `ignored` | `0b0000000000000000`<br>`0x0000` | Signed AFC correction; 1.405 Hz per count, linear to ±3 kHz in narrow mode. |

<a id="field-bk4819-6D-0-0"></a>
**Bits 15:0 · `AFC_VALUE` — AFC value**

Signed AFC correction: 1.405 Hz per count, linear to ±3 kHz in narrow mode; a signal below the receiver frequency reads negative. 0 with the AFC off. No pull-in beyond about ±3.4 kHz in narrow mode. Wide mode: 2.81 Hz/count, tracks to ±5 kHz.

---

[Previous: REG_6C](reg-6C.md) · [Next: REG_6E](reg-6E.md)
