# BK4829 registers

[Index](../index.md) · [By function](groups.md) · [BK4819 registers](../bk4819/index.md) · [Differences](../differences.md) · [JSON](../registers.json)

Registers are listed in ascending address order for lookup.
See [registers by function](groups.md) for the grouped view.
Access codes are explained in the [index](../index.md#access-codes).

| Register | Name | Group | Reset |
|---|---|---|---|
| [`REG_00`](reg-00.md) | Soft reset and chip ID | [Control and status](groups.md#control-and-status) | `0x4829` |
| [`REG_01`](reg-01.md) | Chip identification (undocumented; BK4819 0x0006, BK4829 0x238B) | [Control and status](groups.md#control-and-status) | `0x238B` |
| [`REG_02`](reg-02.md) | Interrupt flags | [Control and status](groups.md#control-and-status) | `0x0001` |
| [`REG_03`](reg-03.md) | Unused (reads 0) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_04`](reg-04.md) | Unused (reads 0) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_05`](reg-05.md) | Chip identification (undocumented; BK4819 0x7812, BK4829 0x7819) | [Control and status](groups.md#control-and-status) | `0x7819` |
| [`REG_06`](reg-06.md) | Undocumented (reads 0) | [Power and front end](groups.md#power-and-front-end) | `0x0000` |
| [`REG_07`](reg-07.md) | CTCSS/CDCSS frequency word | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_08`](reg-08.md) | CDCSS code | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_09`](reg-09.md) | DTMF / SelCall coefficient table (write port) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_0A`](reg-0A.md) | GPIO input levels | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_0B`](reg-0B.md) | DTMF code and FSK status | [Control and status](groups.md#control-and-status) | `0xCF02` |
| [`REG_0C`](reg-0C.md) | Status: sub-audio, VOX, squelch, interrupt | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_0D`](reg-0D.md) | Frequency scan busy flag and result, high 11 bits | [Control and status](groups.md#control-and-status) | `0x8000` |
| [`REG_0E`](reg-0E.md) | Frequency scan result, low 16 bits | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_0F`](reg-0F.md) | AGC state (status) | [Control and status](groups.md#control-and-status) | `0x63DE` |
| [`REG_10`](reg-10.md) | RX AGC gain table, index 0 | [Power and front end](groups.md#power-and-front-end) | `0x0038` |
| [`REG_11`](reg-11.md) | RX AGC gain table, index 1 | [Power and front end](groups.md#power-and-front-end) | `0x025A` |
| [`REG_12`](reg-12.md) | RX AGC gain table, index 2 | [Power and front end](groups.md#power-and-front-end) | `0x037B` |
| [`REG_13`](reg-13.md) | RX AGC gain table, index 3 (highest gain) | [Power and front end](groups.md#power-and-front-end) | `0x03DE` |
| [`REG_14`](reg-14.md) | RX AGC gain table, index -1 (lowest gain) | [Power and front end](groups.md#power-and-front-end) | `0x0000` |
| [`REG_15`](reg-15.md) | Undocumented (bit 1 shifts RSSI) | [Power and front end](groups.md#power-and-front-end) | `0x8005` |
| [`REG_16`](reg-16.md) | Undocumented (BK4829 storage; BK4819 reads 0) | [Control and status](groups.md#control-and-status) | `0x8080` |
| [`REG_17`](reg-17.md) | Undocumented (BK4829 TX path bit 0; BK4819 reads 0) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x7839` |
| [`REG_18`](reg-18.md) | Undocumented (reset 0x4525) | [Control and status](groups.md#control-and-status) | `0x4525` |
| [`REG_19`](reg-19.md) | Mic AGC | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x9041` |
| [`REG_1A`](reg-1A.md) | Crystal oscillator bias | [Power and front end](groups.md#power-and-front-end) | `0x5850` |
| [`REG_1B`](reg-1B.md) | Undocumented (Tone1 TX path bit 11) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x2200` |
| [`REG_1C`](reg-1C.md) | Undocumented (BK4829 front end) | [Power and front end](groups.md#power-and-front-end) | `0x0000` |
| [`REG_1D`](reg-1D.md) | IF / NCO select (BK4829) | [Power and front end](groups.md#power-and-front-end) | `0x2AAB` |
| [`REG_1E`](reg-1E.md) | Undocumented (front end and tone path) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x4C51` |
| [`REG_1F`](reg-1F.md) | PLL charge pump | [Power and front end](groups.md#power-and-front-end) | `0x5454` |
| [`REG_20`](reg-20.md) | Undocumented (BK4829: AGC status) | [Control and status](groups.md#control-and-status) | `0x6000` |
| [`REG_21`](reg-21.md) | Undocumented (RX setup) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x06D8` |
| [`REG_22`](reg-22.md) | Undocumented (reset 0x4D08) | [Control and status](groups.md#control-and-status) | `0x4D08` |
| [`REG_23`](reg-23.md) | Undocumented (reset 0x8410) | [Control and status](groups.md#control-and-status) | `0x8410` |
| [`REG_24`](reg-24.md) | DTMF / SelCall detector control | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x8C5E` |
| [`REG_25`](reg-25.md) | Undocumented (reset 0xC1BA) | [Control and status](groups.md#control-and-status) | `0xC1BA` |
| [`REG_26`](reg-26.md) | Undocumented (BK4819 storage; BK4829 reads 0) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_27`](reg-27.md) | Undocumented (BK4819 storage; BK4829 reads 0) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_28`](reg-28.md) | RX expander (BK4829: noise gate) | [RX audio](groups.md#rx-audio) | `0x0A00` |
| [`REG_29`](reg-29.md) | TX compressor | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0xA600` |
| [`REG_2A`](reg-2A.md) | Undocumented (AM front end) | [Power and front end](groups.md#power-and-front-end) | `0x5109` |
| [`REG_2B`](reg-2B.md) | AF filter disables, RX and TX | [RX audio](groups.md#rx-audio) | `0x0000` |
| [`REG_2C`](reg-2C.md) | Undocumented (AF filters and gains) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x3462` |
| [`REG_2D`](reg-2D.md) | Undocumented (BK4829: RX attenuator) | [RX audio](groups.md#rx-audio) | `0x4B18` |
| [`REG_2E`](reg-2E.md) | CTCSS/CDCSS TX gain 2 | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x9608` |
| [`REG_2F`](reg-2F.md) | AF attenuators and gains (layout differs per chip) | [RX audio](groups.md#rx-audio) | `0x98D8` |
| [`REG_30`](reg-30.md) | Power and link enables | [Power and front end](groups.md#power-and-front-end) | `0x0000` |
| [`REG_31`](reg-31.md) | Function enables | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_32`](reg-32.md) | Frequency scan control | [Power and front end](groups.md#power-and-front-end) | `0x0244` |
| [`REG_33`](reg-33.md) | GPIO output enable and value | [Control and status](groups.md#control-and-status) | `0xFF00` |
| [`REG_34`](reg-34.md) | GPIO 4-6 output function | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_35`](reg-35.md) | GPIO 0-3 output function | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_36`](reg-36.md) | PA bias and gain | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x003F` |
| [`REG_37`](reg-37.md) | LDO and reference control | [Power and front end](groups.md#power-and-front-end) | `0x1F00` |
| [`REG_38`](reg-38.md) | RF frequency, low 16 bits | [Power and front end](groups.md#power-and-front-end) | `0x3A98` |
| [`REG_39`](reg-39.md) | RF frequency, high 16 bits | [Power and front end](groups.md#power-and-front-end) | `0x0271` |
| [`REG_3A`](reg-3A.md) | Undocumented (no effect found; reset 0x049A) | [Power and front end](groups.md#power-and-front-end) | `0x049A` |
| [`REG_3B`](reg-3B.md) | Crystal frequency, low 16 bits | [Power and front end](groups.md#power-and-front-end) | `0x5880` |
| [`REG_3C`](reg-3C.md) | Crystal frequency, high bits and mode | [Power and front end](groups.md#power-and-front-end) | `0x4F88` |
| [`REG_3D`](reg-3D.md) | IF select (BK4819) | [Power and front end](groups.md#power-and-front-end) | `0x0000` |
| [`REG_3E`](reg-3E.md) | Band selection threshold | [Power and front end](groups.md#power-and-front-end) | `0x8E6A` |
| [`REG_3F`](reg-3F.md) | Interrupt enables | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_40`](reg-40.md) | TX deviation | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x34D0` |
| [`REG_41`](reg-41.md) | Undocumented (TX tone path) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x81C3` |
| [`REG_42`](reg-42.md) | Undocumented (demodulator, AM) | [Power and front end](groups.md#power-and-front-end) | `0x6B5A` |
| [`REG_43`](reg-43.md) | Filter bandwidths and bandwidth mode | [RX audio](groups.md#rx-audio) | `0x4048` |
| [`REG_44`](reg-44.md) | TX 300 Hz response coefficient a1 | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x9009` |
| [`REG_45`](reg-45.md) | TX 300 Hz response coefficient a2 | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x31A9` |
| [`REG_46`](reg-46.md) | VOX on threshold | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0xA050` |
| [`REG_47`](reg-47.md) | AF output select and options | [RX audio](groups.md#rx-audio) | `0x6140` |
| [`REG_48`](reg-48.md) | RX AF gains | [RX audio](groups.md#rx-audio) | `0x338F` |
| [`REG_49`](reg-49.md) | RF AGC thresholds | [Power and front end](groups.md#power-and-front-end) | `0x2830` |
| [`REG_4A`](reg-4A.md) | Undocumented (RSSI / noise readout) | [Power and front end](groups.md#power-and-front-end) | `0x5448` |
| [`REG_4B`](reg-4B.md) | Mic gain, ALC, weak-signal filter switch | [Power and front end](groups.md#power-and-front-end) | `0x710D` |
| [`REG_4C`](reg-4C.md) | Undocumented (reset 0xA520) | [Power and front end](groups.md#power-and-front-end) | `0xA520` |
| [`REG_4D`](reg-4D.md) | Squelch: glitch threshold to open | [RX audio](groups.md#rx-audio) | `0xA020` |
| [`REG_4E`](reg-4E.md) | Squelch: glitch threshold to close, delays | [RX audio](groups.md#rx-audio) | `0x6F08` |
| [`REG_4F`](reg-4F.md) | Squelch: noise thresholds | [RX audio](groups.md#rx-audio) | `0x2F2E` |
| [`REG_50`](reg-50.md) | AF TX mute | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_51`](reg-51.md) | CTCSS/CDCSS TX control | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_52`](reg-52.md) | Sub-audio detection settings | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x028F` |
| [`REG_53`](reg-53.md) | Undocumented (no effect found) | [Power and front end](groups.md#power-and-front-end) | `0x1130` |
| [`REG_54`](reg-54.md) | RX 300 Hz response coefficient a1 | [RX audio](groups.md#rx-audio) | `0x9009` |
| [`REG_55`](reg-55.md) | RX 300 Hz response coefficient a2 | [RX audio](groups.md#rx-audio) | `0x31A9` |
| [`REG_56`](reg-56.md) | Undocumented (reset 0x1021) | [Power and front end](groups.md#power-and-front-end) | `0x1021` |
| [`REG_57`](reg-57.md) | Undocumented (reset 0x0000) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_58`](reg-58.md) | FSK modem mode | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_59`](reg-59.md) | FSK control | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_5A`](reg-5A.md) | FSK sync bytes 0-1 | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x85CF` |
| [`REG_5B`](reg-5B.md) | FSK sync bytes 2-3 | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0xAB45` |
| [`REG_5C`](reg-5C.md) | FSK packet options | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x56F9` |
| [`REG_5D`](reg-5D.md) | FSK packet length | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0F00` |
| [`REG_5E`](reg-5E.md) | FSK FIFO thresholds | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x3044` |
| [`REG_5F`](reg-5F.md) | FSK FIFO data port | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0xC5E1` |
| [`REG_60`](reg-60.md) | Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_61`](reg-61.md) | RSSI in dB (undocumented readout) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_62`](reg-62.md) | Level readouts (undocumented) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_63`](reg-63.md) | Glitch counter | [Control and status](groups.md#control-and-status) | `0x00FF` |
| [`REG_64`](reg-64.md) | Voice amplitude (VOX) | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_65`](reg-65.md) | Ex-noise | [Control and status](groups.md#control-and-status) | `0xFF7F` |
| [`REG_66`](reg-66.md) | Undocumented level readout | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_67`](reg-67.md) | RSSI | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_68`](reg-68.md) | CTCSS scan result | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x8769` |
| [`REG_69`](reg-69.md) | CDCSS scan result, high | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x8A5D` |
| [`REG_6A`](reg-6A.md) | CDCSS scan result, low | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0FA5` |
| [`REG_6B`](reg-6B.md) | In-band audio meter (undocumented) | [Control and status](groups.md#control-and-status) | `0x1015` |
| [`REG_6C`](reg-6C.md) | Undocumented status (read-only) | [Control and status](groups.md#control-and-status) | `0x481F` |
| [`REG_6D`](reg-6D.md) | AFC value | [Power and front end](groups.md#power-and-front-end) | `0x0000` |
| [`REG_6E`](reg-6E.md) | Undocumented status (BK4829 tone-dependent) | [Control and status](groups.md#control-and-status) | `0x0000` |
| [`REG_6F`](reg-6F.md) | AF level readout | [Control and status](groups.md#control-and-status) | `0x3000` |
| [`REG_70`](reg-70.md) | Tone1 / Tone2 enable and gain | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x0000` |
| [`REG_71`](reg-71.md) | Tone1 frequency word | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x8517` |
| [`REG_72`](reg-72.md) | Tone2 / FSK rate word | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x2854` |
| [`REG_73`](reg-73.md) | AFC control | [Power and front end](groups.md#power-and-front-end) | `0x4682` |
| [`REG_74`](reg-74.md) | TX 3 kHz response coefficients a1, a2 | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0xF50B` |
| [`REG_75`](reg-75.md) | RX 3 kHz response coefficients a1, a2 | [RX audio](groups.md#rx-audio) | `0xF50B` |
| [`REG_76`](reg-76.md) | Undocumented (holds writes) | [Control and status](groups.md#control-and-status) | `0xE380` |
| [`REG_77`](reg-77.md) | Undocumented (strong-input squelch bit) | [Power and front end](groups.md#power-and-front-end) | `0xA8FF` |
| [`REG_78`](reg-78.md) | Squelch: RSSI thresholds | [RX audio](groups.md#rx-audio) | `0x4846` |
| [`REG_79`](reg-79.md) | VOX off threshold and interval | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x4040` |
| [`REG_7A`](reg-7A.md) | VOX timing | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0x889A` |
| [`REG_7B`](reg-7B.md) | RSSI correction table | [Power and front end](groups.md#power-and-front-end) | `0xAE34` |
| [`REG_7C`](reg-7C.md) | Undocumented (RSSI table in firmware) | [Power and front end](groups.md#power-and-front-end) | `0x8000` |
| [`REG_7D`](reg-7D.md) | Mic sensitivity and RSSI readout offset | [TX, tones and FSK](groups.md#tx-tones-and-fsk) | `0xE51C` |
| [`REG_7E`](reg-7E.md) | AGC fix and DC filters | [RX audio](groups.md#rx-audio) | `0x302E` |
| [`REG_7F`](reg-7F.md) | Reserved (reads 0) | [Control and status](groups.md#control-and-status) | `0x0000` |
