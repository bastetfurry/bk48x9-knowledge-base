# Known limitations

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

These areas remain open:

- The tone-generator start phase is not fully characterised.
- The [REG_02&lt;15&gt;](bk4819/reg-02.md#field-bk4819-02-0-0)/<14> TX FIFO flags are not fully settled on the BK4829.
- The [REG_2F&lt;11:9&gt;](bk4819/reg-2F.md#field-bk4819-2F-0-3) and <13:12> contributions to the BK4829 RX AF level are not fully separated.
- Only the 00 and 11 endpoints of the BK4829 [REG_2F&lt;13:12&gt;](bk4819/reg-2F.md#field-bk4819-2F-0-2) attenuation are measured; the 01 and 10 codes are not.
- [REG_3D](bk4819/reg-3D.md) write effects beyond the tested patterns (2AAB/0000/5556) are untested.
- The level meanings of [REG_6F&lt;7:0&gt;](bk4819/reg-6F.md#field-bk4819-6F-0-2) and [REG_6E&lt;11:8&gt;](bk4819/reg-6E.md#field-bk4819-6E-0-2)/<7:0> on the BK4829 are unconfirmed.
- Weak-FSK sensitivity is not measured in absolute terms.
- The cause of the [REG_40](bk4819/reg-40.md) deviation non-linearity is unknown.
- A benefit from the narrow filter is not established.
- The BK4819 2B<1> low-pass effect remains board-dependent and unresolved.

The BK4829 microphone path is not measured.
