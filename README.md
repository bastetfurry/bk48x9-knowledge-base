# BK4819 / BK4829 register documentation

This project is an effort to gather and document what the registers of the
Beken **BK4819** and **BK4829** single-chip FM/AM transceivers actually do.
The available datasheets are incomplete or wrong in places, so the reference
combines published documentation, open-source firmware practice, and bench
observations into one structured source of truth.

The documentation is built from a central JSON dataset and rendered as Markdown
register pages, with a small Python toolchain and browser editor for
maintenance. The generated reference is in [docs/index.md](docs/index.md), and
the browser viewer at the repository root renders it as a normal web page.

## Quick start

```sh
python3 tools/regtool.py validate
python3 tools/regtool.py coverage
python3 tools/regtool.py build
python3 tools/serve.py
```

`tools/serve.py` starts a local server on port 8100:

- `http://localhost:8100/` — rendered documentation
- `http://localhost:8100/editor` — browser editor
- `http://localhost:8100/docs/index.md` — raw Markdown

## Contributing

Contributions are welcome in either of these forms:

- **Updated JSON data as a pull request** — correct a register, field, access
  behavior, reset value, description, or reference page in
  `data/registers.json` or `data/pages.json`, then run
  `python3 tools/regtool.py validate` and `python3 tools/regtool.py build`.
- **Findings as text in an issue** — describe what you observed, even without
  preparing a pull request. Useful details include the chip and radio, firmware
  or test setup, register address and bits, what you wrote or read, and the
  behavior you saw. Corrections to datasheet claims and negative results are
  useful too.

Small, focused issues and pull requests are easier to review than large ones.
If you are unsure how a finding should be represented in the JSON schema, open
an issue with the observation first.

## Documentation

- [Register reference](docs/index.md)
- [Repository layout, data model, tooling, and editing workflow](TECHNICAL.md)
