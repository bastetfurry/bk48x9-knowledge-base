# Technical documentation

This document covers the repository layout, data files, tooling, and editing
workflow. For the project overview and contribution guidelines, see
[README.md](README.md).

## Repository layout

```text
README.md                 project overview
TECHNICAL.md              this document
index.html                rendered documentation viewer
data/                     editable source JSON
  registers.json
  pages.json
docs/                     generated documentation (do not edit by hand)
tools/                    scripts, tests, editor UI, and vendored libraries
  regtool.py
  serve.py
  editor.html
  test_regtool.py
  vendor/
```

No external dependencies are required.

## Generated pages

The generated pages are:

- `docs/index.md` — documentation overview and access-code legend
- `docs/bk4819/index.md` — BK4819 address-sorted register index
- `docs/bk4819/groups.md` — BK4819 registers grouped by function
- `docs/bk4819/reg-XX.md` — one page per BK4819 register
- `docs/bk4829/index.md` — BK4829 address-sorted register index
- `docs/bk4829/groups.md` — BK4829 registers grouped by function
- `docs/bk4829/reg-XX.md` — one page per BK4829 register
- `docs/differences.md` — reset, layout, and access differences
- `docs/<page-slug>.md` — reference pages from `data/pages.json`
- `docs/registers.json` — copy of the data for readers

`tools/serve.py` serves `index.html` at `/` and the editor at `/editor`. The
editor sidebar switches between Registers and Pages. Page Markdown is
edited with EasyMDE and can be split or previewed. Saving validates both JSON
files and rebuilds `docs/`. The viewer uses the bundled `marked` library (MIT).

Edit `data/registers.json` or `data/pages.json`, then rebuild. Never edit files
under `docs/` by hand.

## Data model

`data/registers.json` contains the register data:

```json
{
  "schema": 1,
  "chips": ["bk4819", "bk4829"],
  "registers": [
    {
      "address": 48,
      "name": "Power and link enables",
      "group": "Power and front end",
      "reset": { "bk4819": 0, "bk4829": 0 },
      "layouts": [
        {
          "chips": ["bk4819"],
          "when": "optional condition or mode",
          "notes": "optional register notes",
          "usage": "optional usage notes",
          "fields": [
            {
              "symbol": "VCO_CAL_EN",
              "name": "VCO calibration enable",
              "bits": [15],
              "read": "rw",
              "write": "rw",
              "summary": "short table text",
              "description": "longer field description"
            }
          ]
        }
      ]
    }
  ]
}
```

Notes:

- Fields use explicit bit lists, so non-contiguous fields work naturally.
- A layout covers a set of chips. Use another layout when a chip or mode has a
  different interpretation of the same register.
- Masks are derived from the bit list and are not stored.
- A layout should have one field per bit. Missing bits are reported as warnings.
- `notes`, `usage`, `when`, `name`, `symbol`, `summary`, and `description` are
  optional. Reset values may be `null` when unknown.
- All facts in `data/registers.json` are reader-facing. There are no evidence
  IDs, confidence matrices, citations, or provenance records.
- Read and write code definitions are generated in the
  [access-code section of the documentation index](docs/index.md#access-codes).

## Reference pages

`data/pages.json` stores editable prose pages as Markdown:

```json
{
  "schema": 1,
  "pages": [
    {
      "slug": "interface",
      "title": "Interface",
      "order": 20,
      "markdown": "- 128 registers...",
      "link_chip": "bk4819"
    }
  ]
}
```

`slug` becomes `docs/<slug>.md`; `order` controls navigation order. The
optional `link_chip` turns `REG_XX` references in that page into links to the
chosen chip page. Leave it out to keep references plain.

## Editing

The JSON can be edited directly, then validated. The helper commands make
common changes without hand-editing structure. By default they operate on all
chips; use `--chips bk4819` or `--chips bk4819,bk4829` to narrow them.

```sh
# Register basics
python3 tools/regtool.py add-register 0x30 --name "Power and link enables" \
  --group "Power and front end" --reset bk4819=0x0000 --reset bk4829=0x0000
python3 tools/regtool.py set-register 0x30 --name "New name" --reset bk4819=0x0001

# Layout notes and mode label
python3 tools/regtool.py set-layout 0x02 --chips all \
  --notes "Register notes" --usage "How to use it"

# Add or change a field
python3 tools/regtool.py add-field 0x30 --chips all --symbol VCO_CAL_EN \
  --name "VCO calibration enable" --bits 15:13,11 \
  --read rw --write rw \
  --summary "Short summary" --description "Longer description"

python3 tools/regtool.py set-field 0x30 VCO_CAL_EN --chips all \
  --summary "Updated summary" --read status
python3 tools/regtool.py remove-field 0x30 VCO_CAL_EN --chips bk4819
```

A field can be selected in `set-field` and `remove-field` by symbol, name, or
bit range such as `15:13,11`. Passing an empty string to `--summary`,
`--description`, `--notes`, or `--usage` removes it. If a chip has several
layouts, add `--layout <name>` to select one.

Every edit is validated before saving. Values are normalized to stable order
and formatting so diffs stay readable. `validate` exits with an error when the
data is structurally invalid; `coverage` lists missing resets, uncovered bits,
and missing summaries or descriptions.

## Tests

```sh
python3 -m unittest discover -s tools -v
```
