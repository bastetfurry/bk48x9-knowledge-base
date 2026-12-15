# BK4819 registers by function

[Index](../index.md) · [Address index](index.md) · [BK4829 registers](../bk4829/index.md) · [Differences](../differences.md) · [JSON](../registers.json)

Registers grouped by subsystem. See the [address index](index.md) for lookup.

<a id="control-and-status"></a>
## Control and status

- [`REG_00`](reg-00.md) — Soft reset and chip ID
- [`REG_01`](reg-01.md) — Chip identification (undocumented; BK4819 0x0006, BK4829 0x238B)
- [`REG_02`](reg-02.md) — Interrupt flags
- [`REG_03`](reg-03.md) — Unused (reads 0)
- [`REG_04`](reg-04.md) — Unused (reads 0)
- [`REG_05`](reg-05.md) — Chip identification (undocumented; BK4819 0x7812, BK4829 0x7819)
- [`REG_0A`](reg-0A.md) — GPIO input levels
- [`REG_0B`](reg-0B.md) — DTMF code and FSK status
- [`REG_0C`](reg-0C.md) — Status: sub-audio, VOX, squelch, interrupt
- [`REG_0D`](reg-0D.md) — Frequency scan busy flag and result, high 11 bits
- [`REG_0E`](reg-0E.md) — Frequency scan result, low 16 bits
- [`REG_0F`](reg-0F.md) — AGC state (status)
- [`REG_16`](reg-16.md) — Undocumented (BK4829 storage; BK4819 reads 0)
- [`REG_18`](reg-18.md) — Undocumented (reset 0x4525)
- [`REG_20`](reg-20.md) — Undocumented (BK4829: AGC status)
- [`REG_22`](reg-22.md) — Undocumented (reset 0x4D08)
- [`REG_23`](reg-23.md) — Undocumented (reset 0x8410)
- [`REG_25`](reg-25.md) — Undocumented (reset 0xC1BA)
- [`REG_26`](reg-26.md) — Undocumented (BK4819 storage; BK4829 reads 0)
- [`REG_27`](reg-27.md) — Undocumented (BK4819 storage; BK4829 reads 0)
- [`REG_33`](reg-33.md) — GPIO output enable and value
- [`REG_34`](reg-34.md) — GPIO 4-6 output function
- [`REG_35`](reg-35.md) — GPIO 0-3 output function
- [`REG_3F`](reg-3F.md) — Interrupt enables
- [`REG_57`](reg-57.md) — Undocumented (reset 0x0000)
- [`REG_60`](reg-60.md) — Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0)
- [`REG_61`](reg-61.md) — RSSI in dB (undocumented readout)
- [`REG_62`](reg-62.md) — Level readouts (undocumented)
- [`REG_63`](reg-63.md) — Glitch counter
- [`REG_65`](reg-65.md) — Ex-noise
- [`REG_66`](reg-66.md) — Undocumented level readout
- [`REG_67`](reg-67.md) — RSSI
- [`REG_6B`](reg-6B.md) — In-band audio meter (undocumented)
- [`REG_6C`](reg-6C.md) — Undocumented status (read-only)
- [`REG_6E`](reg-6E.md) — Undocumented status (BK4829 tone-dependent)
- [`REG_6F`](reg-6F.md) — AF level readout
- [`REG_76`](reg-76.md) — Undocumented (holds writes)
- [`REG_7F`](reg-7F.md) — Reserved (reads 0)

<a id="power-and-front-end"></a>
## Power and front end

- [`REG_06`](reg-06.md) — Undocumented (reads 0)
- [`REG_10`](reg-10.md) — RX AGC gain table, index 0
- [`REG_11`](reg-11.md) — RX AGC gain table, index 1
- [`REG_12`](reg-12.md) — RX AGC gain table, index 2
- [`REG_13`](reg-13.md) — RX AGC gain table, index 3 (highest gain)
- [`REG_14`](reg-14.md) — RX AGC gain table, index -1 (lowest gain)
- [`REG_15`](reg-15.md) — Undocumented (bit 1 shifts RSSI)
- [`REG_1A`](reg-1A.md) — Crystal oscillator bias
- [`REG_1C`](reg-1C.md) — Undocumented (BK4829 front end)
- [`REG_1D`](reg-1D.md) — IF / NCO select (BK4829)
- [`REG_1F`](reg-1F.md) — PLL charge pump
- [`REG_2A`](reg-2A.md) — Undocumented (AM front end)
- [`REG_30`](reg-30.md) — Power and link enables
- [`REG_32`](reg-32.md) — Frequency scan control
- [`REG_37`](reg-37.md) — LDO and reference control
- [`REG_38`](reg-38.md) — RF frequency, low 16 bits
- [`REG_39`](reg-39.md) — RF frequency, high 16 bits
- [`REG_3A`](reg-3A.md) — Undocumented (no effect found; reset 0x049A)
- [`REG_3B`](reg-3B.md) — Crystal frequency, low 16 bits
- [`REG_3C`](reg-3C.md) — Crystal frequency, high bits and mode
- [`REG_3D`](reg-3D.md) — IF select (BK4819)
- [`REG_3E`](reg-3E.md) — Band selection threshold
- [`REG_42`](reg-42.md) — Undocumented (demodulator, AM)
- [`REG_49`](reg-49.md) — RF AGC thresholds
- [`REG_4A`](reg-4A.md) — Undocumented (RSSI / noise readout)
- [`REG_4B`](reg-4B.md) — Mic gain, ALC, weak-signal filter switch
- [`REG_4C`](reg-4C.md) — Undocumented (reset 0xA520)
- [`REG_53`](reg-53.md) — Undocumented (no effect found)
- [`REG_56`](reg-56.md) — Undocumented (reset 0x1021)
- [`REG_6D`](reg-6D.md) — AFC value
- [`REG_73`](reg-73.md) — AFC control
- [`REG_77`](reg-77.md) — Undocumented (strong-input squelch bit)
- [`REG_7B`](reg-7B.md) — RSSI correction table
- [`REG_7C`](reg-7C.md) — Undocumented (RSSI table in firmware)

<a id="tx-tones-and-fsk"></a>
## TX, tones and FSK

- [`REG_07`](reg-07.md) — CTCSS/CDCSS frequency word
- [`REG_08`](reg-08.md) — CDCSS code
- [`REG_09`](reg-09.md) — DTMF / SelCall coefficient table (write port)
- [`REG_17`](reg-17.md) — Undocumented (BK4829 TX path bit 0; BK4819 reads 0)
- [`REG_19`](reg-19.md) — Mic AGC
- [`REG_1B`](reg-1B.md) — Undocumented (Tone1 TX path bit 11)
- [`REG_1E`](reg-1E.md) — Undocumented (front end and tone path)
- [`REG_21`](reg-21.md) — Undocumented (RX setup)
- [`REG_24`](reg-24.md) — DTMF / SelCall detector control
- [`REG_29`](reg-29.md) — TX compressor
- [`REG_2C`](reg-2C.md) — Undocumented (AF filters and gains)
- [`REG_2E`](reg-2E.md) — CTCSS/CDCSS TX gain 2
- [`REG_31`](reg-31.md) — Function enables
- [`REG_36`](reg-36.md) — PA bias and gain
- [`REG_40`](reg-40.md) — TX deviation
- [`REG_41`](reg-41.md) — Undocumented (TX tone path)
- [`REG_44`](reg-44.md) — TX 300 Hz response coefficient a1
- [`REG_45`](reg-45.md) — TX 300 Hz response coefficient a2
- [`REG_46`](reg-46.md) — VOX on threshold
- [`REG_50`](reg-50.md) — AF TX mute
- [`REG_51`](reg-51.md) — CTCSS/CDCSS TX control
- [`REG_52`](reg-52.md) — Sub-audio detection settings
- [`REG_58`](reg-58.md) — FSK modem mode
- [`REG_59`](reg-59.md) — FSK control
- [`REG_5A`](reg-5A.md) — FSK sync bytes 0-1
- [`REG_5B`](reg-5B.md) — FSK sync bytes 2-3
- [`REG_5C`](reg-5C.md) — FSK packet options
- [`REG_5D`](reg-5D.md) — FSK packet length
- [`REG_5E`](reg-5E.md) — FSK FIFO thresholds
- [`REG_5F`](reg-5F.md) — FSK FIFO data port
- [`REG_64`](reg-64.md) — Voice amplitude (VOX)
- [`REG_68`](reg-68.md) — CTCSS scan result
- [`REG_69`](reg-69.md) — CDCSS scan result, high
- [`REG_6A`](reg-6A.md) — CDCSS scan result, low
- [`REG_70`](reg-70.md) — Tone1 / Tone2 enable and gain
- [`REG_71`](reg-71.md) — Tone1 frequency word
- [`REG_72`](reg-72.md) — Tone2 / FSK rate word
- [`REG_74`](reg-74.md) — TX 3 kHz response coefficients a1, a2
- [`REG_79`](reg-79.md) — VOX off threshold and interval
- [`REG_7A`](reg-7A.md) — VOX timing
- [`REG_7D`](reg-7D.md) — Mic sensitivity and RSSI readout offset

<a id="rx-audio"></a>
## RX audio

- [`REG_28`](reg-28.md) — RX expander (BK4829: noise gate)
- [`REG_2B`](reg-2B.md) — AF filter disables, RX and TX
- [`REG_2D`](reg-2D.md) — Undocumented (BK4829: RX attenuator)
- [`REG_2F`](reg-2F.md) — AF attenuators and gains (layout differs per chip)
- [`REG_43`](reg-43.md) — Filter bandwidths and bandwidth mode
- [`REG_47`](reg-47.md) — AF output select and options
- [`REG_48`](reg-48.md) — RX AF gains
- [`REG_4D`](reg-4D.md) — Squelch: glitch threshold to open
- [`REG_4E`](reg-4E.md) — Squelch: glitch threshold to close, delays
- [`REG_4F`](reg-4F.md) — Squelch: noise thresholds
- [`REG_54`](reg-54.md) — RX 300 Hz response coefficient a1
- [`REG_55`](reg-55.md) — RX 300 Hz response coefficient a2
- [`REG_75`](reg-75.md) — RX 3 kHz response coefficients a1, a2
- [`REG_78`](reg-78.md) — Squelch: RSSI thresholds
- [`REG_7E`](reg-7E.md) — AGC fix and DC filters
