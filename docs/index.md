# BK4819 / BK4829 register reference

Generated from [`registers.json`](registers.json).

## Chip documents

- [BK4819 registers](bk4819/index.md)
- [BK4829 registers](bk4829/index.md)
- [Chip differences](differences.md)
- [JSON data](registers.json)

## Reference pages

- [Overview](overview.md)
- [Interface](interface.md)
- [Read behavior](read-behavior.md)
- [Chip differences](chip-differences.md)
- [Registers to leave alone](cautions.md)
- [AF output select](af-output.md)
- [Signal chains](signal-chains.md)
- [FSK modem](fsk-modem.md)
- [Formulas and units](formulas.md)
- [Known limitations](limitations.md)

<a id="access-codes"></a>
## Access codes

The read and write columns use separate codes because readback is not always the
written value.

### Read

| Code | Meaning |
|---|---|
| `rw` | Reads back the stored value |
| `ro` | Read-only constant or identification value |
| `status` | Live or status value, not the written value |
| `zero` | Always reads 0 |
| `one` | Always reads 1 |
| `alias` | Readback of another field |
| `port` | Read port |
| `mixed` | Different bits in the field read differently |
| `none` | No read behavior / not implemented |

### Write

| Code | Meaning |
|---|---|
| `rw` | Normal writable field |
| `w1c` | Write 1 to clear; reads as status |
| `ignored` | Writes are ignored |
| `port` | Write port or trigger |
| `mixed` | Different bits in the field write differently |
| `none` | No write behavior / not implemented |
