# REG_15 — Undocumented (bit 1 shifts RSSI)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-15.md) · [Differences](../differences.md)

**Reset:** `0x8005`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:2`<br>`0xFFFC` | [`UNDOCUMENTED15_2`](#field-bk4829-15-1-0) | `rw` / `rw` | `0b10000000000001`<br>`0x2001` | No function described; reset 0x8005. |
| `1`<br>`0x0002` | [`RSSI_BIT1`](#field-bk4829-15-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | At a strong signal, setting bit 1 raised the RSSI read-back by about 19 counts (3/3 on a UV-K1); other levels untested. |
| `0`<br>`0x0001` | [`UNDOCUMENTED0`](#field-bk4829-15-1-2) | `rw` / `rw` | `0b1`<br>`0x1` | No function described; reset 0x8005. |

<a id="field-bk4829-15-1-0"></a>
**Bits 15:2 · `UNDOCUMENTED15_2` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-15-1-1"></a>
**Bits 1 · `RSSI_BIT1` — Undocumented RSSI control**

Measured on a UV-K1 in RX at 144.925 MHz with a 1 kHz tone. Base [REG_15](reg-15.md) = 0x8005 read RSSI 302/320/320; [REG_15](reg-15.md) = 0x8007 read 340/339/339; restore 0x8005 read 320/320/320, 3 rounds in one 20.6 s key-up. The set level was stable at 339-340 and the clear level settled at 320, so the stable difference is +19 counts (+20 against the round-1 set level); the round-1 pre-set base was 302 while its own restore read 320, so the raw +38 span is treated as baseline drift. The BK4819 side is device-dependent (RT-890 +34; UV-K5 V1 about -5 at strong signal). +19 counts is not dB, not an absolute level, and not a BK4819 differential. Other levels and TX were untested.

<a id="field-bk4829-15-1-2"></a>
**Bits 0 · `UNDOCUMENTED0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_14](reg-14.md) · [Next: REG_16](reg-16.md)
