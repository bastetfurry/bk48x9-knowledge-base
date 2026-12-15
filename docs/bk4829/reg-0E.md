# REG_0E — Frequency scan result, low 16 bits

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-0E.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`SCAN_FREQ_LOW`](#field-bk4829-0E-1-0) | `status` / `ignored` | `0b0000000000000000`<br>`0x0000` | Frequency found, low 16 bits (10 Hz units). Not measured; assumed as on the BK4819. |

<a id="field-bk4829-0E-1-0"></a>
**Bits 15:0 · `SCAN_FREQ_LOW` — Scan frequency, low 16 bits**

Not measured; assumed as on the BK4819. Frequency found = [REG_0D&lt;10:0&gt;](reg-0D.md#field-bk4829-0D-1-2) × 65536 + [REG_0E&lt;15:0&gt;](reg-0E.md#field-bk4829-0E-1-0), in 10 Hz units (Beken doc). Scan control is in [REG_32](reg-32.md).

---

[Previous: REG_0D](reg-0D.md) · [Next: REG_0F](reg-0F.md)
