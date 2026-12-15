# REG_4D — Squelch: glitch threshold to open

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-4D.md) · [Differences](../differences.md)

**Reset:** `0xA020`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`DELAYS`](#field-bk4829-4D-1-0) | `rw` / `rw` | `0b10100000`<br>`0xA0` | Function not established; static strong-level meter sweep only. |
| `7:0`<br>`0x00FF` | [`GLITCH_OPEN`](#field-bk4829-4D-1-1) | `rw` / `rw` | `0b00100000`<br>`0x20` | [REG_4D&lt;7:0&gt;](reg-4D.md#field-bk4829-4D-1-1) = glitch threshold to open; the squelch can open when 63 <= it. |

<a id="field-bk4829-4D-1-0"></a>
**Bits 15:8 · `DELAYS` — Delays (documented)**

The delays function of [REG_4D&lt;15:8&gt;](reg-4D.md#field-bk4829-4D-1-0) is not established. A static strong-signal sweep of [REG_4D&lt;15:8&gt;](reg-4D.md#field-bk4829-4D-1-0) = 00/AA/55/FF with the low byte held 0x0F (0x000F/0xAA0F/0x550F/0xFF0F) left RSSI 302, noise 18-20, glitch 0, squelch 1 and AGC 0 on a UV-K1, 3 rounds in one key-up; no static meter effect. Delay timing was not tested; the base restore was 0xA00A (low byte 0x0A) and the test low byte was 0x0F, so this is not a delay claim and there is no absolute dBm claim.

<a id="field-bk4829-4D-1-1"></a>
**Bits 7:0 · `GLITCH_OPEN` — Glitch threshold to open**

[REG_4D&lt;7:0&gt;](reg-4D.md#field-bk4829-4D-1-1) = glitch threshold to open: the squelch can open when 63 <= it (the Beken list's labels are swapped, as on the BK4819)

---

[Previous: REG_4C](reg-4C.md) · [Next: REG_4E](reg-4E.md)
