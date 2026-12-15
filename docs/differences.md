# BK4819 / BK4829 differences

[Index](index.md) · [BK4819](bk4819/index.md) · [BK4829](bk4829/index.md)

Reset values and default-layout field behavior that differ between chips.

## Reset values

| Register | Name | BK4819 | BK4829 |
|---|---|---|---|
| [`REG_00`](bk4819/reg-00.md) | Soft reset and chip ID | `0x4819` | `0x4829` |
| [`REG_01`](bk4819/reg-01.md) | Chip identification (undocumented; BK4819 0x0006, BK4829 0x238B) | `0x0006` | `0x238B` |
| [`REG_05`](bk4819/reg-05.md) | Chip identification (undocumented; BK4819 0x7812, BK4829 0x7819) | `0x7812` | `0x7819` |
| [`REG_0B`](bk4819/reg-0B.md) | DTMF code and FSK status | `0xC702` | `0xCF02` |
| [`REG_0F`](bk4819/reg-0F.md) | AGC state (status) | `0x6FDE` | `0x63DE` |
| [`REG_16`](bk4819/reg-16.md) | Undocumented (BK4829 storage; BK4819 reads 0) | `0x0000` | `0x8080` |
| [`REG_17`](bk4819/reg-17.md) | Undocumented (BK4829 TX path bit 0; BK4819 reads 0) | `0x0000` | `0x7839` |
| [`REG_1D`](bk4819/reg-1D.md) | IF / NCO select (BK4829) | `0x0000` | `0x2AAB` |
| [`REG_20`](bk4819/reg-20.md) | Undocumented (BK4829: AGC status) | `0x0000` | `0x6000` |
| [`REG_26`](bk4819/reg-26.md) | Undocumented (BK4819 storage; BK4829 reads 0) | `0x33B0` | `0x0000` |
| [`REG_27`](bk4819/reg-27.md) | Undocumented (BK4819 storage; BK4829 reads 0) | `0x1430` | `0x0000` |
| [`REG_28`](bk4819/reg-28.md) | RX expander (BK4829: noise gate) | `0x6B38` | `0x0A00` |
| [`REG_29`](bk4819/reg-29.md) | TX compressor | `0xAB40` | `0xA600` |
| [`REG_2A`](bk4819/reg-2A.md) | Undocumented (AM front end) | `0x4711` | `0x5109` |
| [`REG_2B`](bk4819/reg-2B.md) | AF filter disables, RX and TX | `0xC000` | `0x0000` |
| [`REG_2C`](bk4819/reg-2C.md) | Undocumented (AF filters and gains) | `0x5B05` | `0x3462` |
| [`REG_2D`](bk4819/reg-2D.md) | Undocumented (BK4829: RX attenuator) | `0x1038` | `0x4B18` |
| [`REG_2E`](bk4819/reg-2E.md) | CTCSS/CDCSS TX gain 2 | `0x0204` | `0x9608` |
| [`REG_2F`](bk4819/reg-2F.md) | AF attenuators and gains (layout differs per chip) | `0xF49B` | `0x98D8` |
| [`REG_3D`](bk4819/reg-3D.md) | IF select (BK4819) | `0x2AAB` | `0x0000` |
| [`REG_42`](bk4819/reg-42.md) | Undocumented (demodulator, AM) | `0x6B5C` | `0x6B5A` |
| [`REG_48`](bk4819/reg-48.md) | RX AF gains | `0x33CF` | `0x338F` |
| [`REG_4A`](bk4819/reg-4A.md) | Undocumented (RSSI / noise readout) | `0x5450` | `0x5448` |
| [`REG_4B`](bk4819/reg-4B.md) | Mic gain, ALC, weak-signal filter switch | `0x7100` | `0x710D` |
| [`REG_50`](bk4819/reg-50.md) | AF TX mute | `0x3B20` | `0x0000` |
| [`REG_53`](bk4819/reg-53.md) | Undocumented (no effect found) | `0xE66C` | `0x1130` |
| [`REG_5E`](bk4819/reg-5E.md) | FSK FIFO thresholds | `0x3204` | `0x3044` |
| [`REG_5F`](bk4819/reg-5F.md) | FSK FIFO data port | `0x4EF5` | `0xC5E1` |
| [`REG_68`](bk4819/reg-68.md) | CTCSS scan result | `0x8678` | `0x8769` |
| [`REG_69`](bk4819/reg-69.md) | CDCSS scan result, high | `0x8000` | `0x8A5D` |
| [`REG_6A`](bk4819/reg-6A.md) | CDCSS scan result, low | `0x0002` | `0x0FA5` |
| [`REG_6B`](bk4819/reg-6B.md) | In-band audio meter (undocumented) | `0x1612` | `0x1015` |
| [`REG_6C`](bk4819/reg-6C.md) | Undocumented status (read-only) | `0x00AC` | `0x481F` |
| [`REG_6E`](bk4819/reg-6E.md) | Undocumented status (BK4829 tone-dependent) | `0x4F00` | `0x0000` |
| [`REG_6F`](bk4819/reg-6F.md) | AF level readout | `0x0000` | `0x3000` |
| [`REG_76`](bk4819/reg-76.md) | Undocumented (holds writes) | `0xA126` | `0xE380` |
| [`REG_7D`](bk4819/reg-7D.md) | Mic sensitivity and RSSI readout offset | `0xE550` | `0xE51C` |

## Field layout and access

| Register | Name | Bits | BK4819 | BK4829 |
|---|---|---|---|---|
| [`REG_09`](bk4819/reg-09.md) | DTMF / SelCall coefficient table (write port) | 11:8 | Reserved (zero/ignored) | Reserved (none/none) |
| [`REG_0B`](bk4819/reg-0B.md) | DTMF code and FSK status | 5 | FSK frame being received (status/ignored) | Constant (zero/ignored) |
| [`REG_0B`](bk4819/reg-0B.md) | DTMF code and FSK status | 3 | FSK frame complete (status/ignored) | FSK RX frame complete (status/ignored) |
| [`REG_0C`](bk4819/reg-0C.md) | Status: sub-audio, VOX, squelch, interrupt | 8 | Constant (zero/ignored) | Undocumented status (ro/ignored) |
| [`REG_0F`](bk4819/reg-0F.md) | AGC state (status) | 12:10 | AGC index copy (status/ignored) | Constant (zero/ignored) |
| [`REG_16`](bk4819/reg-16.md) | Undocumented (BK4829 storage; BK4819 reads 0) | 15:0 | Reserved (zero/ignored) | Undocumented (rw/rw) |
| [`REG_17`](bk4819/reg-17.md) | Undocumented (BK4829 TX path bit 0; BK4819 reads 0) | 15:1 | Reserved (zero/ignored) | Undocumented (rw/rw) |
| [`REG_17`](bk4819/reg-17.md) | Undocumented (BK4829 TX path bit 0; BK4819 reads 0) | 0 | Reserved (zero/ignored) | TX path (rw/rw) |
| [`REG_1B`](bk4819/reg-1B.md) | Undocumented (Tone1 TX path bit 11) | 13 | Undocumented status (ro/ignored) | Undocumented (rw/rw) |
| [`REG_1B`](bk4819/reg-1B.md) | Undocumented (Tone1 TX path bit 11) | 8 | Undocumented status (ro/ignored) | Reserved (one/ignored) |
| [`REG_1B`](bk4819/reg-1B.md) | Undocumented (Tone1 TX path bit 11) | 6 | Undocumented (rw/rw) | Reserved (one/ignored) |
| [`REG_1B`](bk4819/reg-1B.md) | Undocumented (Tone1 TX path bit 11) | 4 | Undocumented status (ro/ignored) | Undocumented (rw/rw) |
| [`REG_1B`](bk4819/reg-1B.md) | Undocumented (Tone1 TX path bit 11) | 0 | Undocumented status (ro/ignored) | Undocumented (rw/rw) |
| [`REG_1C`](bk4819/reg-1C.md) | Undocumented (BK4829 front end) | 15:0 | Reserved (zero/ignored) | Undocumented front end (rw/rw) |
| [`REG_1D`](bk4819/reg-1D.md) | IF / NCO select (BK4829) | 15:13 | Reserved (zero/ignored) | IF / NCO b (rw/rw) |
| [`REG_1D`](bk4819/reg-1D.md) | IF / NCO select (BK4829) | 12:0 | Reserved (zero/ignored) | IF / NCO n (rw/rw) |
| [`REG_20`](bk4819/reg-20.md) | Undocumented (BK4829: AGC status) | 15:13 | Undocumented (rw/rw) | AGC index status (status/ignored) |
| [`REG_20`](bk4819/reg-20.md) | Undocumented (BK4829: AGC status) | 12:10 | Undocumented (rw/rw) | Constant (zero/ignored) |
| [`REG_20`](bk4819/reg-20.md) | Undocumented (BK4829: AGC status) | 9:8 | Undocumented (rw/rw) | AGC level status (status/ignored) |
| [`REG_20`](bk4819/reg-20.md) | Undocumented (BK4829: AGC status) | 7:0 | Undocumented (rw/rw) | Constant (zero/ignored) |
| [`REG_21`](bk4819/reg-21.md) | Undocumented (RX setup) | 15:0 | Undocumented (no effect in RX; DTMF untested) (rw/rw) | Undocumented (no effect in RX or TX; DTMF untested) (rw/rw) |
| [`REG_26`](bk4819/reg-26.md) | Undocumented (BK4819 storage; BK4829 reads 0) | 15:0 | Undocumented (rw/rw) | Reserved (zero/ignored) |
| [`REG_27`](bk4819/reg-27.md) | Undocumented (BK4819 storage; BK4829 reads 0) | 15:0 | Undocumented (rw/rw) | Reserved (zero/ignored) |
| [`REG_28`](bk4819/reg-28.md) | RX expander (BK4829: noise gate) | 15:14 | Expander ratio (rw/rw) | No effect found (RX with a signal) (rw/rw) |
| [`REG_28`](bk4819/reg-28.md) | RX expander (BK4829: noise gate) | 13:9 | Expander 0 dB point (rw/rw) | No effect found (RX with a signal) (rw/rw) |
| [`REG_28`](bk4819/reg-28.md) | RX expander (BK4829: noise gate) | 8 | Expander 0 dB point (rw/rw) | Noise-gate enable (rw/rw) |
| [`REG_28`](bk4819/reg-28.md) | RX expander (BK4829: noise gate) | 7 | Expander 0 dB point (rw/rw) | Noise-gate RX mute (rw/rw) |
| [`REG_28`](bk4819/reg-28.md) | RX expander (BK4829: noise gate) | 6:0 | Expander noise point (rw/rw) | Noise-gate threshold (rw/rw) |
| [`REG_2F`](bk4819/reg-2F.md) | AF attenuators and gains (layout differs per chip) | 13:12 | Undocumented (no effect in RX) (rw/rw) | RX AF gain, high bits (rw/rw) |
| [`REG_2F`](bk4819/reg-2F.md) | AF attenuators and gains (layout differs per chip) | 11:9 | TX attenuator (rw/rw) | RX AF gain (rw/rw) |
| [`REG_2F`](bk4819/reg-2F.md) | AF attenuators and gains (layout differs per chip) | 8:6 | RX AF attenuator (rw/rw) | AF attenuator (rw/rw) |
| [`REG_30`](bk4819/reg-30.md) | Power and link enables | 14 | No effect found (RX and TX) (rw/rw) | Undocumented (rw/rw) |
| [`REG_31`](bk4819/reg-31.md) | Function enables | 15:8 | No effect found (RX, single bits) (rw/rw) | No effect found (TX, single bits) (rw/rw) |
| [`REG_31`](bk4819/reg-31.md) | Function enables | 6 | Undocumented (rw/rw) | No effect found (RX and TX) (rw/rw) |
| [`REG_3A`](bk4819/reg-3A.md) | Undocumented (no effect found; reset 0x049A) | 15:0 | No effect found (RX) (rw/rw) | No effect found (TX) (rw/rw) |
| [`REG_3D`](bk4819/reg-3D.md) | IF select (BK4819) | 15:13 | IF / NCO b (rw/rw) | Reserved (none/none) |
| [`REG_3D`](bk4819/reg-3D.md) | IF select (BK4819) | 12:0 | IF / NCO n (rw/rw) | Reserved (none/none) |
| [`REG_40`](bk4819/reg-40.md) | TX deviation | 15:13 | Undocumented (001 vs 000: no deviation change) (rw/rw) | No effect found (TX, all values) (rw/rw) |
| [`REG_42`](bk4819/reg-42.md) | Undocumented (demodulator, AM) | 15 | FM demodulator control (rw/rw) | Undocumented (no effect in FM) (rw/rw) |
| [`REG_42`](bk4819/reg-42.md) | Undocumented (demodulator, AM) | 14:0 | Undocumented (no effect in FM RX) (rw/rw) | Undocumented (no effect in FM) (rw/rw) |
| [`REG_43`](bk4819/reg-43.md) | Filter bandwidths and bandwidth mode | 3 | No effect found (RX) (rw/rw) | No effect found (TX tones) (rw/rw) |
| [`REG_46`](bk4819/reg-46.md) | VOX on threshold | 15:11 | No effect found (VOX levels) (rw/rw) | Undocumented (rw/rw) |
| [`REG_47`](bk4819/reg-47.md) | AF output select and options | 14 | No effect found (RX and TX) (rw/rw) | No effect found (RX audio) (rw/rw) |
| [`REG_4B`](bk4819/reg-4B.md) | Mic gain, ALC, weak-signal filter switch | 15:13 | Undocumented (three values tested, no difference) (rw/rw) | Undocumented (rw/rw) |
| [`REG_50`](bk4819/reg-50.md) | AF TX mute | 15 | AF TX mute (rw/rw) | AF TX mute (zero/ignored) |
| [`REG_50`](bk4819/reg-50.md) | AF TX mute | 14:0 | Undocumented (rw/rw) | Reserved (zero/ignored) |
| [`REG_53`](bk4819/reg-53.md) | Undocumented (no effect found) | 15:0 | No effect found (RX) (rw/rw) | No effect found (RX with a signal) (rw/rw) |
| [`REG_58`](bk4819/reg-58.md) | FSK modem mode | 7:6 | FSK RX sync control (undocumented) (rw/rw) | No effect found (FSK TX and RX) (rw/rw) |
| [`REG_60`](bk4819/reg-60.md) | Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0) | 15:10 | Reserved (zero/ignored) | Constant (zero/ignored) |
| [`REG_60`](bk4819/reg-60.md) | Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0) | 9:8 | Reserved (zero/ignored) | Mirror of REG_0C<13:12> (status/ignored) |
| [`REG_60`](bk4819/reg-60.md) | Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0) | 7:1 | Reserved (zero/ignored) | Constant (zero/ignored) |
| [`REG_60`](bk4819/reg-60.md) | Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0) | 0 | Reserved (zero/ignored) | Mirror of REG_0C<10> (status/ignored) |
| [`REG_61`](bk4819/reg-61.md) | RSSI in dB (undocumented readout) | 15:8 | RSSI high byte (status/ignored) | Constant (zero/ignored) |
| [`REG_65`](bk4819/reg-65.md) | Ex-noise | 15:12 | Undocumented status (ro/ignored) | Constant (zero/ignored) |
| [`REG_65`](bk4819/reg-65.md) | Ex-noise | 11 | Constant (one/ignored) | Constant (zero/ignored) |
| [`REG_65`](bk4819/reg-65.md) | Ex-noise | 10:9 | Undocumented status (ro/ignored) | Constant (zero/ignored) |
| [`REG_65`](bk4819/reg-65.md) | Ex-noise | 8 | Constant (one/ignored) | Constant (zero/ignored) |
| [`REG_69`](bk4819/reg-69.md) | CDCSS scan result, high | 15 | Undocumented status (ro/ignored) | CTCSS mode indicator (status/ignored) |
| [`REG_69`](bk4819/reg-69.md) | CDCSS scan result, high | 14 | CTCSS mode indicator (status/ignored) | Constant (zero/ignored) |
| [`REG_6E`](bk4819/reg-6E.md) | Undocumented status (BK4829 tone-dependent) | 11:8 | AF DAC gain read-back (alias/ignored) | Undocumented status (status/ignored) |
| [`REG_6E`](bk4819/reg-6E.md) | Undocumented status (BK4829 tone-dependent) | 7:0 | Constant (zero/ignored) | Undocumented status (status/ignored) |
| [`REG_77`](bk4819/reg-77.md) | Undocumented (strong-input squelch bit) | 15:8 | No effect found (RX) (rw/rw) | Undocumented (rw/rw) |
| [`REG_77`](bk4819/reg-77.md) | Undocumented (strong-input squelch bit) | 4:0 | No effect found (RX) (rw/rw) | Undocumented (rw/rw) |
| [`REG_7C`](bk4819/reg-7C.md) | Undocumented (RSSI table in firmware) | 15:0 | No effect found (RX) (rw/rw) | No effect found (RX with a signal) (rw/rw) |
| [`REG_7E`](bk4819/reg-7E.md) | AGC fix and DC filters | 11:6 | Level code readout (mixed/mixed) | Undocumented (rw/rw) |
