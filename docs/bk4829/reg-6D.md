# REG_6D — AFC value

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-6D.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`AFC_VALUE`](#field-bk4829-6D-1-0) | `status` / `ignored` | `0b0000000000000000`<br>`0x0000` | Signed AFC correction; 0.4207 Hz per count, linear to ±5 kHz in narrow mode. |

<a id="field-bk4829-6D-1-0"></a>
**Bits 15:0 · `AFC_VALUE` — AFC value**

Signed AFC correction: 0.4207 Hz per count (a different scale from the BK4819), linear to ±5 kHz in narrow mode; wide 0.842 Hz/count.

---

[Previous: REG_6C](reg-6C.md) · [Next: REG_6E](reg-6E.md)
