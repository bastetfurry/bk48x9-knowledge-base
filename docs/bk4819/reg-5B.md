# REG_5B — FSK sync bytes 2-3

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-5B.md) · [Differences](../differences.md)

**Reset:** `0xAB45`

**Notes**

Sync bytes 2 and 3 (the register list gives no field here; measured). All 16 bits read-back as written. RX: every byte in use must match: a 1-bit change in any of the 4 bytes on the receiver stops sync (3/3 for each byte, both chips).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`SYNC_BYTE2`](#field-bk4819-5B-0-0) | `rw` / `rw` | `0b10101011`<br>`0xAB` | Third sync byte (reset AB); used only with a 4-byte sync. |
| `7:0`<br>`0x00FF` | [`SYNC_BYTE3`](#field-bk4819-5B-0-1) | `rw` / `rw` | `0b01000101`<br>`0x45` | Fourth sync byte (reset 45); used only with a 4-byte sync. |

<a id="field-bk4819-5B-0-0"></a>
**Bits 15:8 · `SYNC_BYTE2` — Sync byte 2**

Sent third, after [REG_5A](reg-5A.md), when [REG_59&lt;3&gt;](reg-59.md#field-bk4819-59-0-9) = 1; not sent and not checked when [REG_59&lt;3&gt;](reg-59.md#field-bk4819-59-0-9) = 0. Measured on air with an SDR on the UV-K1 (BK4829) and the UV-K5 V1 (BK4819) sending 16-byte frames at 1200 bit/s (other rates where stated), 3 rounds in different orders. Conditions: see the layout notes.

<a id="field-bk4819-5B-0-1"></a>
**Bits 7:0 · `SYNC_BYTE3` — Sync byte 3**

Sent fourth, when [REG_59&lt;3&gt;](reg-59.md#field-bk4819-59-0-9) = 1. Conditions: see the layout notes.

---

[Previous: REG_5A](reg-5A.md) · [Next: REG_5C](reg-5C.md)
