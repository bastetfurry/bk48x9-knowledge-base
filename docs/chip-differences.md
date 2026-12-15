# Chip differences

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

The BK4829 is register-compatible in practice: open firmware drives it through the same API. The main differences:

| Item | BK4819 | BK4829 |
|---|---|---|
| Chip ID ([REG_00](bk4819/reg-00.md)) | 4819 | 4829 |
| Bands (datasheets) | 18-660, 840-1300 MHz | 18-580, 760-1160 MHz |
| Supply | 2.6-3.6 V | 3.0-3.6 V |
| IF / NCO register | 3D (reset 2AAB) | 1D (same law, reset 2AAB); 3D reads 0 and the tested writes did not move the passband |
| Extra registers | — | 16, 17, 1C, 1D hold data; 1C/1D are needed at init (07C0, E555) |
| RX channel filter 43<14:12> | narrower (2.74-6.4 kHz half-width) | 0.5-1.5 kHz wider per code |
| 43<11:9> weak filter | used below the 4B threshold | also used for ~40 ms after every restart; sets the RSSI bandwidth |
| RSSI and AGC | RSSI not compensated for a fixed AGC gain | RSSI gain-compensated |
| AFC value [REG_6D](bk4819/reg-6D.md) | 1.405 Hz/count | 0.4207 Hz/count |
| RX gain1 48<11:10> | 0/-6/-12/-18 dB | 01 = -28 dB, 10/11 below -40 dB |
| [REG_28](bk4819/reg-28.md) | expander with ratio fields | noise gate (8 enable, 6:0 threshold, 7 mute); the expander is fixed |
| [REG_2F](bk4819/reg-2F.md) | 11:9 TX attenuator, 8:6 RX attenuator | 11:9 and 13:12 RX AF gain; the RX attenuator is 2D<12:10> |
| Extra RX filter / mute bits | — | 2B<13:12>, 2C<15:14>, 43<15> (mute), 28<7> (mute) |
| TX gain fields 2C, 2F, 2B<2:0> | act on the mic and the tone generators | the tone generators bypass them |
| 47<0> TX filter bypass | bypasses the mic-path filters, mutes Tone1 | mutes all TX audio: do not set |
| FSK TX flags 02<15>/<14> | as documented | not as documented (see [REG_02](bk4819/reg-02.md)) |
| AM | AF output mode 7 | 31<0> = 1 plus 42/2A front-end values |

The [generated differences page](differences.md) lists register reset values and field layouts that differ in the current data.
