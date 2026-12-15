#!/usr/bin/env python3
"""Lean register documentation tool.

Canonical data lives in data/registers.json and data/pages.json. This script
validates and edits it, and generates the static Markdown documentation under
docs/.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "registers.json"
PAGES_PATH = ROOT / "data" / "pages.json"
DOCS_DIR = ROOT / "docs"

READ_CODES = {
    "rw": "Reads back the stored value",
    "ro": "Read-only constant or identification value",
    "status": "Live or status value, not the written value",
    "zero": "Always reads 0",
    "one": "Always reads 1",
    "alias": "Readback of another field",
    "port": "Read port",
    "mixed": "Different bits in the field read differently",
    "none": "No read behavior / not implemented",
}
WRITE_CODES = {
    "rw": "Normal writable field",
    "w1c": "Write 1 to clear; reads as status",
    "ignored": "Writes are ignored",
    "port": "Write port or trigger",
    "mixed": "Different bits in the field write differently",
    "none": "No write behavior / not implemented",
}

TOP_KEYS = {"schema", "chips", "registers"}
REGISTER_KEYS = {"address", "name", "group", "reset", "layouts"}
LAYOUT_KEYS = {"name", "chips", "when", "notes", "usage", "fields"}
FIELD_KEYS = {"symbol", "name", "bits", "read", "write", "summary", "description"}
PAGE_KEYS = {"slug", "title", "order", "markdown", "link_chip"}
RESERVED_PAGE_SLUGS = {"index", "differences", "registers"}
PAGE_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


# ---------------------------------------------------------------------------
# Loading, parsing, and normalization


def load_data(path: Path = DATA_PATH) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def parse_bits(spec) -> list[int]:
    """Parse '15', '15:13,11' or an explicit list into sorted descending bits."""
    if isinstance(spec, list):
        bits = spec
    else:
        bits = []
        text = str(spec).strip()
        if not text:
            raise ValueError("empty bit specification")
        for part in text.split(","):
            part = part.strip()
            if not part:
                raise ValueError(f"invalid bit specification: {spec!r}")
            if ":" in part:
                hi_s, lo_s = part.split(":", 1)
                hi, lo = int(hi_s, 0), int(lo_s, 0)
                if hi < lo:
                    raise ValueError(f"bit range is backwards: {part!r}")
                bits.extend(range(lo, hi + 1))
            else:
                bits.append(int(part, 0))
    if any(not isinstance(b, int) or isinstance(b, bool) or not 0 <= b <= 15 for b in bits):
        raise ValueError(f"bit outside 0..15 in {spec!r}")
    if len(set(bits)) != len(bits):
        raise ValueError(f"duplicate bit in {spec!r}")
    return sorted(bits, reverse=True)


def format_bits(bits: list[int]) -> str:
    """Collapse a sorted bit list into readable descending ranges."""
    if not bits:
        return ""
    ordered = sorted(set(bits))
    ranges: list[tuple[int, int]] = []
    start = prev = ordered[0]
    for bit in ordered[1:]:
        if bit == prev + 1:
            prev = bit
            continue
        ranges.append((start, prev))
        start = prev = bit
    ranges.append((start, prev))
    parts = []
    for lo, hi in reversed(ranges):
        parts.append(str(lo) if lo == hi else f"{hi}:{lo}")
    return ",".join(parts)


def bits_mask(bits: list[int]) -> int:
    mask = 0
    for bit in bits:
        mask |= 1 << bit
    return mask


def parse_chips(spec: str, all_chips: list[str]) -> list[str]:
    if spec in {"all", "both"}:
        return list(all_chips)
    wanted = [part.strip().lower() for part in spec.split(",") if part.strip()]
    if not wanted:
        raise ValueError("no chips given")
    unknown = [chip for chip in wanted if chip not in all_chips]
    if unknown:
        raise ValueError(f"unknown chip(s): {', '.join(unknown)}")
    return [chip for chip in all_chips if chip in wanted]


def parse_reset_values(items: list[str] | None, all_chips: list[str]) -> dict[str, int | None]:
    result: dict[str, int | None] = {}
    for item in items or []:
        if "=" not in item:
            raise ValueError(f"reset value must be chip=value, got {item!r}")
        chip, value = item.split("=", 1)
        chip = chip.strip().lower()
        if chip not in all_chips:
            raise ValueError(f"unknown chip in reset value: {chip!r}")
        value = value.strip()
        if value.lower() in {"", "none", "null", "?"}:
            result[chip] = None
        else:
            number = int(value, 0)
            if not 0 <= number <= 0xFFFF:
                raise ValueError(f"reset value outside 0x0000..0xFFFF: {item!r}")
            result[chip] = number
    return result


def normalize(data: dict) -> dict:
    chips = list(data.get("chips", []))
    chip_order = {chip: i for i, chip in enumerate(chips)}
    out: dict = {"schema": 1, "chips": chips, "registers": []}

    for reg in sorted(data.get("registers", []), key=lambda r: r.get("address", 0)):
        new_reg: dict = {
            "address": reg["address"],
            "name": reg.get("name", ""),
            "group": reg.get("group", ""),
        }
        reset_in = reg.get("reset", {})
        new_reg["reset"] = {chip: reset_in.get(chip) for chip in chips}

        layouts = []
        for layout in reg.get("layouts", []):
            new_layout: dict = {}
            if layout.get("name"):
                new_layout["name"] = layout["name"]
            layout_chips = [c for c in chips if c in layout.get("chips", [])]
            new_layout["chips"] = layout_chips
            if layout.get("when"):
                new_layout["when"] = layout["when"]
            if layout.get("notes"):
                new_layout["notes"] = layout["notes"]
            if layout.get("usage"):
                new_layout["usage"] = layout["usage"]

            fields = []
            for field in layout.get("fields", []):
                new_field: dict = {}
                if field.get("symbol"):
                    new_field["symbol"] = field["symbol"]
                new_field["name"] = field.get("name", "")
                new_field["bits"] = sorted(set(field.get("bits", [])), reverse=True)
                new_field["read"] = field.get("read", "none")
                new_field["write"] = field.get("write", "none")
                if field.get("summary"):
                    new_field["summary"] = field["summary"]
                if field.get("description"):
                    new_field["description"] = field["description"]
                fields.append(new_field)
            fields.sort(
                key=lambda f: (
                    -max(f["bits"]) if f["bits"] else 99,
                    -min(f["bits"]) if f["bits"] else 99,
                    f.get("symbol") or f.get("name") or "",
                )
            )
            new_layout["fields"] = fields
            layouts.append(new_layout)
        layouts.sort(
            key=lambda l: (
                min((chip_order.get(c, 99) for c in l["chips"]), default=99),
                l.get("name", ""),
                l.get("when", ""),
            )
        )
        new_reg["layouts"] = layouts
        out["registers"].append(new_reg)

    return out


def save_data(data: dict, path: Path = DATA_PATH) -> None:
    errors, _ = validate(data)
    if errors:
        raise ValueError("refusing to save invalid data:\n" + "\n".join(f"  {e}" for e in errors))
    normalized = normalize(data)
    errors, _ = validate(normalized)
    if errors:
        raise ValueError("refusing to save invalid data:\n" + "\n".join(f"  {e}" for e in errors))
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(normalized, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def load_pages(path: Path = PAGES_PATH) -> dict:
    if not path.exists():
        return {"schema": 1, "pages": []}
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def normalize_pages(pages_data: dict) -> dict:
    pages = []
    for page in pages_data.get("pages", []):
        out: dict = {
            "slug": page.get("slug", ""),
            "title": page.get("title", ""),
            "order": page.get("order", 0),
            "markdown": page.get("markdown", ""),
        }
        if page.get("link_chip"):
            out["link_chip"] = page["link_chip"]
        pages.append(out)
    pages.sort(key=lambda p: (p["order"], p["title"].casefold(), p["slug"]))
    return {"schema": 1, "pages": pages}


def validate_pages(
    pages_data: dict,
    chips: list[str] | None = None,
    reserved_slugs: set[str] | None = None,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(pages_data, dict):
        return ["pages top level must be a JSON object"], warnings
    unknown = set(pages_data) - {"schema", "pages"}
    if unknown:
        errors.append(f"pages: unknown top-level key(s): {', '.join(sorted(unknown))}")
    if pages_data.get("schema") != 1:
        errors.append("pages: schema must be 1")
    pages = pages_data.get("pages")
    if not isinstance(pages, list):
        errors.append("pages: pages must be a list")
        return errors, warnings

    chip_set = set(chips or [])
    reserved = set(RESERVED_PAGE_SLUGS)
    if reserved_slugs:
        reserved |= reserved_slugs
    if chip_set:
        reserved |= chip_set

    seen_slugs: set[str] = set()
    for index, page in enumerate(pages):
        label = f"page #{index + 1}"
        if not isinstance(page, dict):
            errors.append(f"{label}: must be an object")
            continue
        unknown = set(page) - PAGE_KEYS
        if unknown:
            errors.append(f"{label}: unknown key(s): {', '.join(sorted(unknown))}")
        slug = page.get("slug")
        if not isinstance(slug, str) or not PAGE_SLUG_RE.fullmatch(slug):
            errors.append(f"{label}: slug must match {PAGE_SLUG_RE.pattern}")
        else:
            label = f"page {slug!r}"
            if slug in seen_slugs:
                errors.append(f"{label}: duplicate slug")
            seen_slugs.add(slug)
            if slug in reserved:
                errors.append(f"{label}: slug collides with a generated document name")
        title = page.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{label}: title must be a non-empty string")
        order = page.get("order")
        if not isinstance(order, int) or isinstance(order, bool) or order < 0:
            errors.append(f"{label}: order must be a non-negative integer")
        markdown = page.get("markdown")
        if not isinstance(markdown, str):
            errors.append(f"{label}: markdown must be a string")
        elif not markdown.strip():
            warnings.append(f"{label}: markdown body is empty")
        link_chip = page.get("link_chip")
        if link_chip is not None:
            if not isinstance(link_chip, str) or not link_chip:
                errors.append(f"{label}: link_chip must be a chip name or null")
            elif chips and link_chip not in chip_set:
                errors.append(f"{label}: unknown link_chip {link_chip!r}")
    return errors, warnings


def save_pages(data: dict, chips: list[str], path: Path = PAGES_PATH) -> None:
    errors, _ = validate_pages(data, chips)
    if errors:
        raise ValueError("refusing to save invalid pages:\n" + "\n".join(f"  {e}" for e in errors))
    normalized = normalize_pages(data)
    errors, _ = validate_pages(normalized, chips)
    if errors:
        raise ValueError("refusing to save invalid pages:\n" + "\n".join(f"  {e}" for e in errors))
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(normalized, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


# ---------------------------------------------------------------------------
# Validation and coverage


def validate(data: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(data, dict):
        return ["top level must be a JSON object"], warnings
    unknown = set(data) - TOP_KEYS
    if unknown:
        errors.append(f"unknown top-level key(s): {', '.join(sorted(unknown))}")
    if data.get("schema") != 1:
        errors.append("schema must be 1")

    chips = data.get("chips")
    if not isinstance(chips, list) or not chips or not all(isinstance(c, str) and c for c in chips):
        errors.append("chips must be a non-empty list of chip names")
        chips = []
    elif len(set(chips)) != len(chips):
        errors.append("duplicate chip name in chips")
    chip_set = set(chips)

    registers = data.get("registers")
    if not isinstance(registers, list):
        errors.append("registers must be a list")
        return errors, warnings

    seen_addresses: set[int] = set()
    for index, reg in enumerate(registers):
        label = f"register #{index + 1}"
        if not isinstance(reg, dict):
            errors.append(f"{label}: must be an object")
            continue
        address = reg.get("address")
        if isinstance(address, int) and not isinstance(address, bool):
            label = f"REG_{address:02X}"
        unknown = set(reg) - REGISTER_KEYS
        if unknown:
            errors.append(f"{label}: unknown key(s): {', '.join(sorted(unknown))}")
        if not isinstance(address, int) or isinstance(address, bool) or not 0 <= address <= 0x7F:
            errors.append(f"{label}: address must be an integer 0x00..0x7F")
        elif address in seen_addresses:
            errors.append(f"{label}: duplicate address")
        else:
            seen_addresses.add(address)
        if not isinstance(reg.get("name"), str) or not reg.get("name").strip():
            errors.append(f"{label}: name must be a non-empty string")
        if not isinstance(reg.get("group"), str) or not reg.get("group").strip():
            warnings.append(f"{label}: missing group")

        reset = reg.get("reset")
        if not isinstance(reset, dict):
            errors.append(f"{label}: reset must be an object")
        else:
            unknown = set(reset) - chip_set
            if unknown:
                errors.append(f"{label}: reset has unknown chip(s): {', '.join(sorted(unknown))}")
            for chip in chips:
                if chip not in reset:
                    warnings.append(f"{label}: missing reset entry for {chip}")
                value = reset.get(chip)
                if value is not None and (
                    not isinstance(value, int)
                    or isinstance(value, bool)
                    or not 0 <= value <= 0xFFFF
                ):
                    errors.append(f"{label}: reset for {chip} must be null or 0..0xFFFF")

        layouts = reg.get("layouts")
        if not isinstance(layouts, list) or not layouts:
            errors.append(f"{label}: layouts must be a non-empty list")
            continue
        for li, layout in enumerate(layouts):
            ll = f"{label} layout #{li + 1}"
            if not isinstance(layout, dict):
                errors.append(f"{ll}: must be an object")
                continue
            unknown = set(layout) - LAYOUT_KEYS
            if unknown:
                errors.append(f"{ll}: unknown key(s): {', '.join(sorted(unknown))}")
            layout_chips = layout.get("chips")
            if (
                not isinstance(layout_chips, list)
                or not layout_chips
                or not all(isinstance(c, str) and c for c in layout_chips)
            ):
                errors.append(f"{ll}: chips must be a non-empty list")
                layout_chips = []
            elif len(set(layout_chips)) != len(layout_chips):
                errors.append(f"{ll}: duplicate chip in chips")
            unknown = set(layout_chips) - chip_set
            if unknown:
                errors.append(f"{ll}: unknown chip(s): {', '.join(sorted(unknown))}")
            for key in ("name", "when", "notes", "usage"):
                if key in layout and layout[key] is not None and not isinstance(layout[key], str):
                    errors.append(f"{ll}: {key} must be a string")

            fields = layout.get("fields")
            if not isinstance(fields, list):
                errors.append(f"{ll}: fields must be a list")
                continue
            seen_bits: dict[int, str] = {}
            seen_symbols: set[str] = set()
            for fi, field in enumerate(fields):
                fl = f"{ll} field #{fi + 1}"
                if not isinstance(field, dict):
                    errors.append(f"{fl}: must be an object")
                    continue
                unknown = set(field) - FIELD_KEYS
                if unknown:
                    errors.append(f"{fl}: unknown key(s): {', '.join(sorted(unknown))}")
                name = field.get("name")
                if not isinstance(name, str) or not name.strip():
                    errors.append(f"{fl}: name must be a non-empty string")
                symbol = field.get("symbol")
                if symbol is not None:
                    if not isinstance(symbol, str) or not symbol.strip():
                        errors.append(f"{fl}: symbol must be a non-empty string")
                    elif symbol in seen_symbols:
                        warnings.append(f"{ll}: duplicate field symbol {symbol!r}")
                    else:
                        seen_symbols.add(symbol)
                bits = field.get("bits")
                if (
                    not isinstance(bits, list)
                    or not bits
                    or not all(
                        isinstance(b, int) and not isinstance(b, bool) and 0 <= b <= 15 for b in bits
                    )
                ):
                    errors.append(f"{fl}: bits must be a non-empty list of integers 0..15")
                    bits = []
                elif len(set(bits)) != len(bits):
                    errors.append(f"{fl}: duplicate bit in bits")
                else:
                    for bit in bits:
                        if bit in seen_bits:
                            errors.append(
                                f"{ll}: bit {bit} claimed by both {seen_bits[bit]} and "
                                f"{symbol or name or fl}"
                            )
                        else:
                            seen_bits[bit] = symbol or name or fl
                read = field.get("read")
                write = field.get("write")
                if read not in READ_CODES:
                    errors.append(f"{fl}: invalid read code {read!r}")
                if write not in WRITE_CODES:
                    errors.append(f"{fl}: invalid write code {write!r}")
                for key in ("summary", "description"):
                    if key in field and field[key] is not None and not isinstance(field[key], str):
                        errors.append(f"{fl}: {key} must be a string")
            missing = sorted(set(range(16)) - set(seen_bits), reverse=True)
            if missing:
                warnings.append(f"{ll} ({'/'.join(layout_chips)}): uncovered bits {format_bits(missing)}")

    return errors, warnings


def coverage_report(data: dict) -> str:
    chips = data.get("chips", [])
    registers = data.get("registers", [])
    lines: list[str] = []
    layout_count = sum(len(r.get("layouts", [])) for r in registers)
    field_count = sum(len(l.get("fields", [])) for r in registers for l in r.get("layouts", []))
    lines.append(f"{len(registers)} registers, {layout_count} layouts, {field_count} fields")

    missing_reset = [
        f"REG_{r['address']:02X}:{chip}"
        for r in registers
        for chip in chips
        if r.get("reset", {}).get(chip) is None
    ]
    lines.append(f"Missing reset values: {len(missing_reset)}")
    if missing_reset:
        lines.append("  " + ", ".join(missing_reset))

    uncovered = []
    for reg in registers:
        for layout in reg.get("layouts", []):
            covered = {bit for field in layout.get("fields", []) for bit in field.get("bits", [])}
            missing = sorted(set(range(16)) - covered, reverse=True)
            if missing:
                uncovered.append(
                    f"REG_{reg['address']:02X} {'/'.join(layout.get('chips', []))}: "
                    f"{format_bits(missing)}"
                )
    lines.append(f"Layouts with uncovered bits: {len(uncovered)}")
    for item in uncovered:
        lines.append("  " + item)

    no_summary = []
    no_description = []
    for reg in registers:
        for layout in reg.get("layouts", []):
            for field in layout.get("fields", []):
                chips_label = "/".join(layout.get("chips", []))
                label = (
                    f"REG_{reg['address']:02X} [{chips_label}] "
                    f"{field.get('symbol') or field.get('name')}"
                )
                if not field.get("summary"):
                    no_summary.append(label)
                if not field.get("description"):
                    no_description.append(label)
    lines.append(f"Fields without summary: {len(no_summary)}")
    for item in no_summary:
        lines.append("  " + item)
    lines.append(f"Fields without description: {len(no_description)}")
    for item in no_description:
        lines.append("  " + item)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Editing helpers


def find_register(data: dict, address: int) -> dict:
    for reg in data["registers"]:
        if reg.get("address") == address:
            return reg
    raise ValueError(f"register 0x{address:02X} not found")


def layout_for_chip(reg: dict, chip: str, layout_name: str | None = None) -> dict:
    candidates = [l for l in reg.get("layouts", []) if chip in l.get("chips", [])]
    if layout_name is not None:
        candidates = [l for l in candidates if l.get("name") == layout_name]
    if len(candidates) == 1:
        return candidates[0]
    if not candidates:
        detail = f" named {layout_name!r}" if layout_name else ""
        raise ValueError(f"REG_{reg['address']:02X}: no layout for {chip}{detail}")
    names = ", ".join(repr(l.get("name")) for l in candidates)
    raise ValueError(
        f"REG_{reg['address']:02X}: multiple layouts for {chip} ({names}); use --layout"
    )


def find_field(layout: dict, selector: str) -> dict:
    matches = []
    for field in layout.get("fields", []):
        if selector in {field.get("symbol"), field.get("name"), format_bits(field.get("bits", []))}:
            matches.append(field)
    if len(matches) == 1:
        return matches[0]
    if not matches:
        raise ValueError(f"field {selector!r} not found")
    raise ValueError(f"field selector {selector!r} is ambiguous; use a symbol or bit range")


def make_field(args) -> dict:
    field: dict = {}
    if getattr(args, "symbol", None):
        field["symbol"] = args.symbol
    field["name"] = args.name
    field["bits"] = parse_bits(args.bits)
    field["read"] = args.read
    field["write"] = args.write
    if getattr(args, "summary", None):
        field["summary"] = args.summary
    if getattr(args, "description", None):
        field["description"] = args.description
    return field


def set_attr_if_given(target: dict, key: str, value) -> None:
    if value is None:
        return
    if value == "":
        target.pop(key, None)
    else:
        target[key] = value


# ---------------------------------------------------------------------------
# Markdown generation


def hex_word(value: int | None) -> str:
    return "—" if value is None else f"0x{value:04X}"


def extract_bits(value: int | None, bits: list[int]) -> int | None:
    if value is None:
        return None
    result = 0
    for out_pos, bit in enumerate(sorted(bits)):
        if value & (1 << bit):
            result |= 1 << out_pos
    return result


def field_reset_text(register_reset: int | None, bits: list[int]) -> str:
    value = extract_bits(register_reset, bits)
    if value is None:
        return "—"
    width = max(len(bits), 1)
    hex_width = (width + 3) // 4
    binary = format(value, f"0{width}b")
    hexadecimal = format(value, f"0{hex_width}X")
    return f"`0b{binary}`<br>`0x{hexadecimal}`"


def cell(text) -> str:
    if text is None:
        return ""
    return " ".join(str(text).split()).replace("|", "\\|")


def field_label(field: dict) -> str:
    return field.get("symbol") or field.get("name") or "?"


def register_anchor(reg: dict) -> str:
    return f"reg-{reg['address']:02X}"


def default_layout(reg: dict, chip: str) -> dict | None:
    layouts = [l for l in reg.get("layouts", []) if chip in l.get("chips", [])]
    if not layouts:
        return None
    unconditional = [l for l in layouts if not l.get("when")]
    return (unconditional or layouts)[0]


def field_has_detail(field: dict) -> bool:
    description = (field.get("description") or "").strip()
    summary = (field.get("summary") or "").strip()
    return bool(description and description != summary)


def field_anchor(chip: str, address: int, layout_index: int, field_index: int) -> str:
    return f"field-{chip}-{address:02X}-{layout_index}-{field_index}"


def group_anchor(group: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", group.lower()).strip("-")
    return slug or "other"


REGISTER_REF_RE = re.compile(
    r"REG_([0-9A-Fa-f]{2})"
    r"(?:<([0-9A-Fa-f]+(?::[0-9A-Fa-f]+)?(?:,[0-9A-Fa-f]+(?::[0-9A-Fa-f]+)?)*)>)?"
    r"(?![0-9A-Za-z_])"
)
PROTECTED_MARKDOWN_RE = re.compile(r"(`[^`]*`|\[[^\]]*\]\([^)]*\))")


def linkify_register_refs(
    text: str | None,
    chip: str,
    data: dict,
    regs_by_addr: dict[int, dict] | None = None,
    prefix: str = "",
) -> str:
    """Turn REG_XX and REG_XX<bits> references into links.

    prefix is the relative path from the current document to the directory
    containing that chip's reg-XX.md pages (for example "bk4819/" from root
    docs, or "" from inside docs/bk4819/).
    """
    if not text:
        return text or ""
    if regs_by_addr is None:
        regs_by_addr = {reg["address"]: reg for reg in data.get("registers", [])}

    def replace_match(match: re.Match) -> str:
        address = int(match.group(1), 16)
        target = regs_by_addr.get(address)
        if target is None:
            return match.group(0)
        target_path = f"{prefix}reg-{address:02X}.md"
        link_target = target_path
        bits_text = match.group(2)
        if bits_text:
            try:
                bits = parse_bits(bits_text)
            except ValueError:
                bits = None
            if bits:
                layout = default_layout(target, chip)
                if layout is not None:
                    layout_index = target["layouts"].index(layout)
                    for field_index, field in enumerate(layout.get("fields", [])):
                        if field["bits"] == bits and field_has_detail(field):
                            link_target = (
                                f"{target_path}#"
                                f"{field_anchor(chip, address, layout_index, field_index)}"
                            )
                            break
        display = match.group(0).replace("<", "&lt;").replace(">", "&gt;")
        return f"[{display}]({link_target})"

    parts = PROTECTED_MARKDOWN_RE.split(text)
    output: list[str] = []
    for part in parts:
        if not part:
            continue
        if (
            (part.startswith("`") and part.endswith("`"))
            or (part.startswith("[") and "](" in part and part.endswith(")"))
        ):
            output.append(part)
        else:
            output.append(REGISTER_REF_RE.sub(replace_match, part))
    return "".join(output)


def render_field_details(
    field: dict,
    anchor: str,
    chip: str,
    data: dict,
    regs_by_addr: dict[int, dict],
    prefix: str = "",
) -> list[str]:
    if not field_has_detail(field):
        return []
    description = linkify_register_refs(
        (field.get("description") or "").strip(), chip, data, regs_by_addr, prefix
    )
    label = field_label(field)
    name = field.get("name") or ""
    title = f"`{label}`"
    if name and name != label:
        title += f" — {linkify_register_refs(name, chip, data, regs_by_addr, prefix)}"
    lines = [
        f'<a id="{anchor}"></a>',
        f"**Bits {format_bits(field['bits'])} · {title}**",
        "",
        description,
        "",
    ]
    return lines


def render_register_body(
    data: dict,
    chip: str,
    reg: dict,
    regs_by_addr: dict[int, dict],
    prefix: str = "",
) -> list[str]:
    layouts = [l for l in reg.get("layouts", []) if chip in l.get("chips", [])]
    lines: list[str] = []
    if not layouts:
        return ["_No layout recorded for this chip._", ""]
    multiple_for_chip = len(layouts) > 1
    register_reset = reg.get("reset", {}).get(chip)
    for layout in layouts:
        layout_index = reg["layouts"].index(layout)
        layout_name = layout.get("name") or ""
        show_heading = (
            multiple_for_chip
            or bool(layout.get("when"))
            or bool(layout_name and layout_name.upper() != chip.upper())
        )
        if show_heading:
            heading = layout_name or "Layout"
            if layout.get("when"):
                heading += f" — {layout['when']}"
            lines += [f"### {heading}", ""]

        if layout.get("notes"):
            notes = linkify_register_refs(
                layout["notes"].strip(), chip, data, regs_by_addr, prefix
            )
            lines += ["**Notes**", "", notes, ""]
        if layout.get("usage"):
            usage = linkify_register_refs(
                layout["usage"].strip(), chip, data, regs_by_addr, prefix
            )
            lines += ["**Usage**", "", usage, ""]

        lines += [
            "| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |",
            "|---|---|---|---|---|",
        ]
        fields = layout.get("fields", [])
        detail_anchors: dict[int, str] = {}
        for fi, field in enumerate(fields):
            anchor = field_anchor(chip, reg["address"], layout_index, fi)
            has_detail = field_has_detail(field)
            if has_detail:
                detail_anchors[fi] = anchor
            label = cell(field_label(field))
            field_text = f"`{label}`"
            if has_detail:
                field_text = f"[{field_text}](#{anchor})"
            summary = cell(
                linkify_register_refs(
                    field.get("summary") or field.get("name") or "",
                    chip,
                    data,
                    regs_by_addr,
                    prefix,
                )
            )
            lines.append(
                "| "
                + " | ".join(
                    [
                        f"`{format_bits(field['bits'])}`<br>`0x{bits_mask(field['bits']):04X}`",
                        field_text,
                        f"`{field.get('read')}` / `{field.get('write')}`",
                        field_reset_text(register_reset, field["bits"]),
                        summary,
                    ]
                )
                + " |"
            )
        lines.append("")

        for fi, field in enumerate(fields):
            if fi in detail_anchors:
                lines += render_field_details(
                    field, detail_anchors[fi], chip, data, regs_by_addr, prefix
                )
    return lines


def render_register_doc(
    data: dict,
    chip: str,
    reg: dict,
    regs_by_addr: dict[int, dict],
) -> str:
    address = reg["address"]
    group = reg.get("group") or "Other"
    nav = [
        "[Index](../index.md)",
        f"[{chip.upper()} address index](index.md)",
        f"[{group}](groups.md#{group_anchor(group)})",
    ]
    for c in data["chips"]:
        if c != chip:
            nav.append(f"[{c.upper()} version](../{c}/reg-{address:02X}.md)")
    nav.append("[Differences](../differences.md)")
    lines = [
        f"# REG_{address:02X} — {reg['name']}",
        "",
        " · ".join(nav),
        "",
        f"**Reset:** `{hex_word(reg.get('reset', {}).get(chip))}`",
        "",
    ]
    lines += render_register_body(data, chip, reg, regs_by_addr)

    ordered = sorted(data.get("registers", []), key=lambda r: r["address"])
    pos = next(i for i, r in enumerate(ordered) if r["address"] == address)
    footer: list[str] = []
    if pos > 0:
        prev_reg = ordered[pos - 1]
        footer.append(
            f"[Previous: REG_{prev_reg['address']:02X}](reg-{prev_reg['address']:02X}.md)"
        )
    if pos + 1 < len(ordered):
        next_reg = ordered[pos + 1]
        footer.append(
            f"[Next: REG_{next_reg['address']:02X}](reg-{next_reg['address']:02X}.md)"
        )
    if footer:
        lines += ["---", "", " · ".join(footer), ""]
    return "\n".join(lines).rstrip() + "\n"


def render_chip_index(data: dict, chip: str) -> str:
    nav = ["[Index](../index.md)", "[By function](groups.md)"]
    for c in data["chips"]:
        if c != chip:
            nav.append(f"[{c.upper()} registers](../{c}/index.md)")
    nav += ["[Differences](../differences.md)", "[JSON](../registers.json)"]
    lines = [
        f"# {chip.upper()} registers",
        "",
        " · ".join(nav),
        "",
        "Registers are listed in ascending address order for lookup.",
        "See [registers by function](groups.md) for the grouped view.",
        "Access codes are explained in the [index](../index.md#access-codes).",
        "",
        "| Register | Name | Group | Reset |",
        "|---|---|---|---|",
    ]
    for reg in sorted(data["registers"], key=lambda r: r["address"]):
        address = reg["address"]
        group = reg.get("group") or "Other"
        reset = reg.get("reset", {}).get(chip)
        lines.append(
            f"| [`REG_{address:02X}`](reg-{address:02X}.md) "
            f"| {cell(reg['name'])} "
            f"| [{cell(group)}](groups.md#{group_anchor(group)}) "
            f"| `{hex_word(reset)}` |"
        )
    lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_chip_groups(data: dict, chip: str) -> str:
    nav = ["[Index](../index.md)", "[Address index](index.md)"]
    for c in data["chips"]:
        if c != chip:
            nav.append(f"[{c.upper()} registers](../{c}/index.md)")
    nav += ["[Differences](../differences.md)", "[JSON](../registers.json)"]
    lines = [
        f"# {chip.upper()} registers by function",
        "",
        " · ".join(nav),
        "",
        "Registers grouped by subsystem. See the [address index](index.md) for lookup.",
        "",
    ]
    groups: dict[str, list[dict]] = {}
    for reg in sorted(data["registers"], key=lambda r: r["address"]):
        groups.setdefault(reg.get("group") or "Other", []).append(reg)
    for group, regs in groups.items():
        lines += [
            f'<a id="{group_anchor(group)}"></a>',
            f"## {group}",
            "",
        ]
        for reg in regs:
            address = reg["address"]
            lines.append(
                f"- [`REG_{address:02X}`](reg-{address:02X}.md) — {cell(reg['name'])}"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

def render_page_doc(data: dict, page: dict) -> str:
    nav = [
        "[Index](index.md)",
        *[f"[{c.upper()} registers]({c}/index.md)" for c in data["chips"]],
        "[Differences](differences.md)",
    ]
    body = page.get("markdown", "").strip()
    chip = page.get("link_chip")
    if chip in data.get("chips", []):
        body = linkify_register_refs(body, chip, data, prefix=f"{chip}/")
    lines = [
        f"# {page['title']}",
        "",
        " · ".join(nav),
        "",
    ]
    if body:
        lines += [body, ""]
    return "\n".join(lines)


def render_index(data: dict, pages_data: dict | None = None) -> str:
    lines = [
        "# BK4819 / BK4829 register reference",
        "",
        "Generated from [`registers.json`](registers.json).",
        "",
        "## Chip documents",
        "",
    ]
    for chip in data["chips"]:
        lines.append(f"- [{chip.upper()} registers]({chip}/index.md)")
    lines += [
        "- [Chip differences](differences.md)",
        "- [JSON data](registers.json)",
        "",
    ]
    page_items = (pages_data or {}).get("pages", [])
    if page_items:
        lines += ["## Reference pages", ""]
        for page in page_items:
            lines.append(f"- [{page['title']}]({page['slug']}.md)")
        lines.append("")
    lines += [
        '<a id="access-codes"></a>',
        "## Access codes",
        "",
        "The read and write columns use separate codes because readback is not always the",
        "written value.",
        "",
        "### Read",
        "",
        "| Code | Meaning |",
        "|---|---|",
    ]
    for code, meaning in READ_CODES.items():
        lines.append(f"| `{code}` | {meaning} |")
    lines += [
        "",
        "### Write",
        "",
        "| Code | Meaning |",
        "|---|---|",
    ]
    for code, meaning in WRITE_CODES.items():
        lines.append(f"| `{code}` | {meaning} |")
    lines.append("")
    return "\n".join(lines)


def render_differences(data: dict) -> str:
    lines = [
        "# BK4819 / BK4829 differences",
        "",
        "[Index](index.md) · "
        + " · ".join(f"[{c.upper()}]({c}/index.md)" for c in data["chips"]),
        "",
        "Reset values and default-layout field behavior that differ between chips.",
        "",
    ]
    chips = data["chips"]
    if len(chips) != 2:
        lines += ["A two-chip comparison is only generated when the data has two chips.", ""]
        return "\n".join(lines)
    left, right = chips

    reset_rows = []
    for reg in sorted(data["registers"], key=lambda r: r["address"]):
        lv = reg.get("reset", {}).get(left)
        rv = reg.get("reset", {}).get(right)
        if lv != rv:
            reset_rows.append(
                f"| [`REG_{reg['address']:02X}`]({left}/reg-{reg['address']:02X}.md) "
                f"| {cell(reg['name'])} | `{hex_word(lv)}` | `{hex_word(rv)}` |"
            )
    lines += ["## Reset values", ""]
    if reset_rows:
        lines += [
            f"| Register | Name | {left.upper()} | {right.upper()} |",
            "|---|---|---|---|",
            *reset_rows,
            "",
        ]
    else:
        lines += ["No reset differences.", ""]

    diff_rows = []
    for reg in sorted(data["registers"], key=lambda r: r["address"]):
        by_bit: dict[str, dict[int, str]] = {}
        for chip in (left, right):
            layout = default_layout(reg, chip)
            mapping: dict[int, str] = {}
            for field in (layout or {}).get("fields", []):
                label = field.get("name") or field_label(field)
                desc = f"{label} ({field.get('read')}/{field.get('write')})"
                for bit in field["bits"]:
                    mapping[bit] = desc
            by_bit[chip] = mapping

        bit = 15
        while bit >= 0:
            lv = by_bit[left].get(bit, "—")
            rv = by_bit[right].get(bit, "—")
            if lv == rv:
                bit -= 1
                continue
            hi = bit
            while bit > 0 and by_bit[left].get(bit - 1, "—") == lv and by_bit[right].get(bit - 1, "—") == rv:
                bit -= 1
            lo = bit
            bits = list(range(lo, hi + 1))
            diff_rows.append(
                f"| [`REG_{reg['address']:02X}`]({left}/reg-{reg['address']:02X}.md) "
                f"| {cell(reg['name'])} | {format_bits(bits)} | {lv} | {rv} |"
            )
            bit -= 1

    lines += ["## Field layout and access", ""]
    if diff_rows:
        lines += [
            f"| Register | Name | Bits | {left.upper()} | {right.upper()} |",
            "|---|---|---|---|---|",
            *diff_rows,
            "",
        ]
    else:
        lines += ["No default-layout field differences.", ""]
    return "\n".join(lines)


def build_docs(
    data: dict,
    out_dir: Path = DOCS_DIR,
    pages_data: dict | None = None,
) -> list[Path]:
    errors, _ = validate(data)
    if errors:
        raise ValueError("cannot build invalid data:\n" + "\n".join(f"  {e}" for e in errors))
    if pages_data is None:
        pages_data = load_pages() if PAGES_PATH.exists() else {"schema": 1, "pages": []}
    page_errors, _ = validate_pages(pages_data, data.get("chips", []))
    if page_errors:
        raise ValueError("cannot build invalid pages:\n" + "\n".join(f"  {e}" for e in page_errors))
    pages_data = normalize_pages(pages_data)

    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    regs_by_addr = {reg["address"]: reg for reg in data.get("registers", [])}
    documents = {
        "index.md": render_index(data, pages_data),
        "differences.md": render_differences(data),
    }
    ordered_regs = sorted(data.get("registers", []), key=lambda r: r["address"])
    for chip in data["chips"]:
        documents[f"{chip}/index.md"] = render_chip_index(data, chip)
        documents[f"{chip}/groups.md"] = render_chip_groups(data, chip)
        for reg in ordered_regs:
            documents[f"{chip}/reg-{reg['address']:02X}.md"] = render_register_doc(
                data, chip, reg, regs_by_addr
            )
    for page in pages_data["pages"]:
        documents[f"{page['slug']}.md"] = render_page_doc(data, page)

    for chip in data["chips"]:
        chip_dir = out_dir / chip
        chip_dir.mkdir(parents=True, exist_ok=True)
        for stale in chip_dir.glob("reg-*.md"):
            stale.unlink()
        old_flat = out_dir / f"{chip}.md"
        if old_flat.exists():
            old_flat.unlink()

    for name, text in documents.items():
        path = out_dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(path)
    json_path = out_dir / "registers.json"
    json_path.write_text(
        json.dumps(normalize(data), indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    written.append(json_path)
    return written


# ---------------------------------------------------------------------------
# CLI


def cmd_validate(args) -> int:
    data = load_data(Path(args.data) if args.data else DATA_PATH)
    errors, warnings = validate(data)
    pages_path = Path(args.pages) if getattr(args, "pages", None) else PAGES_PATH
    pages_data = load_pages(pages_path) if pages_path.exists() else {"schema": 1, "pages": []}
    page_errors, page_warnings = validate_pages(pages_data, data.get("chips", []))
    errors += [f"pages: {error}" for error in page_errors]
    warnings += [f"pages: {warning}" for warning in page_warnings]
    for warning in warnings:
        print(f"warning: {warning}")
    for error in errors:
        print(f"error: {error}")
    print(f"Validation: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


def cmd_coverage(args) -> int:
    data = load_data(Path(args.data) if args.data else DATA_PATH)
    errors, _ = validate(data)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1
    print(coverage_report(data))
    pages_path = Path(args.pages) if getattr(args, "pages", None) else PAGES_PATH
    pages_count = len(load_pages(pages_path).get("pages", [])) if pages_path.exists() else 0
    print(f"Reference pages: {pages_count}")
    return 0


def cmd_build(args) -> int:
    data = load_data(Path(args.data) if args.data else DATA_PATH)
    pages_path = Path(args.pages) if getattr(args, "pages", None) else PAGES_PATH
    pages_data = load_pages(pages_path) if pages_path.exists() else {"schema": 1, "pages": []}
    out_dir = Path(args.out) if args.out else DOCS_DIR
    try:
        written = build_docs(data, out_dir, pages_data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(written)} files to {out_dir}")
    return 0


def mutate_and_save(args, mutate) -> int:
    path = Path(args.data) if getattr(args, "data", None) else DATA_PATH
    data = load_data(path)
    draft = copy.deepcopy(data)
    try:
        mutate(draft)
        save_data(draft, path)
    except (ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Updated {path}")
    return 0


def cmd_add_register(args) -> int:
    def mutate(data):
        address = int(args.address, 0)
        if any(reg.get("address") == address for reg in data["registers"]):
            raise ValueError(f"register 0x{address:02X} already exists")
        chips = parse_chips(args.chips, data["chips"])
        resets = parse_reset_values(args.reset, data["chips"])
        reg = {
            "address": address,
            "name": args.name,
            "group": args.group,
            "reset": {chip: resets.get(chip) for chip in data["chips"]},
            "layouts": [{"chips": [chip], "fields": []} for chip in chips],
        }
        data["registers"].append(reg)

    return mutate_and_save(args, mutate)


def cmd_set_register(args) -> int:
    def mutate(data):
        reg = find_register(data, int(args.address, 0))
        if args.name is not None:
            reg["name"] = args.name
        if args.group is not None:
            reg["group"] = args.group
        if args.reset:
            reg.setdefault("reset", {}).update(parse_reset_values(args.reset, data["chips"]))

    return mutate_and_save(args, mutate)


def cmd_set_layout(args) -> int:
    def mutate(data):
        reg = find_register(data, int(args.address, 0))
        chips = parse_chips(args.chips, data["chips"])
        for chip in chips:
            layout = layout_for_chip(reg, chip, args.layout)
            set_attr_if_given(layout, "name", args.name)
            set_attr_if_given(layout, "when", args.when)
            set_attr_if_given(layout, "notes", args.notes)
            set_attr_if_given(layout, "usage", args.usage)

    return mutate_and_save(args, mutate)


def cmd_add_field(args) -> int:
    def mutate(data):
        reg = find_register(data, int(args.address, 0))
        chips = parse_chips(args.chips, data["chips"])
        field = make_field(args)
        if field["read"] not in READ_CODES:
            raise ValueError(f"invalid read code {field['read']!r}")
        if field["write"] not in WRITE_CODES:
            raise ValueError(f"invalid write code {field['write']!r}")
        for chip in chips:
            layout = layout_for_chip(reg, chip, args.layout)
            for existing in layout["fields"]:
                if field.get("symbol") and existing.get("symbol") == field.get("symbol"):
                    raise ValueError(f"{chip}: symbol {field['symbol']!r} already exists")
                overlap = set(existing["bits"]) & set(field["bits"])
                if overlap:
                    raise ValueError(
                        f"{chip}: bits {format_bits(overlap)} already used by "
                        f"{field_label(existing)}"
                    )
            layout["fields"].append(copy.deepcopy(field))

    return mutate_and_save(args, mutate)


def cmd_set_field(args) -> int:
    def mutate(data):
        reg = find_register(data, int(args.address, 0))
        chips = parse_chips(args.chips, data["chips"])
        updates = {}
        for key in ("symbol", "name", "read", "write", "summary", "description"):
            value = getattr(args, key)
            if value is not None:
                updates[key] = value
        if "bits" in args and args.bits is not None:
            updates["bits"] = parse_bits(args.bits)
        targets = [find_field(layout_for_chip(reg, chip, args.layout), args.field) for chip in chips]
        for target in targets:
            for key, value in updates.items():
                if value == "":
                    target.pop(key, None)
                else:
                    target[key] = copy.deepcopy(value)

    return mutate_and_save(args, mutate)


def cmd_remove_field(args) -> int:
    def mutate(data):
        reg = find_register(data, int(args.address, 0))
        chips = parse_chips(args.chips, data["chips"])
        for chip in chips:
            layout = layout_for_chip(reg, chip, args.layout)
            field = find_field(layout, args.field)
            layout["fields"].remove(field)

    return mutate_and_save(args, mutate)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", help=f"JSON data file (default: {DATA_PATH.name})")
    parser.add_argument("--pages", help=f"pages JSON file (default: {PAGES_PATH.name})")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("validate", help="check the JSON data")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("coverage", help="report missing resets, bits, and prose")
    p.set_defaults(func=cmd_coverage)

    p = sub.add_parser("build", help="generate Markdown under docs/")
    p.add_argument("--out", help=f"output directory (default: {DOCS_DIR.name}/)")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("add-register", help="add a register")
    p.add_argument("address", help="register address, e.g. 0x30")
    p.add_argument("--name", required=True)
    p.add_argument("--group", default="Other")
    p.add_argument("--chips", default="all", help="chip list or 'all'")
    p.add_argument(
        "--reset", action="append", metavar="CHIP=VALUE", help="e.g. bk4819=0x0000"
    )
    p.set_defaults(func=cmd_add_register)

    p = sub.add_parser("set-register", help="edit a register's name, group, or reset")
    p.add_argument("address")
    p.add_argument("--name")
    p.add_argument("--group")
    p.add_argument("--reset", action="append", metavar="CHIP=VALUE")
    p.set_defaults(func=cmd_set_register)

    p = sub.add_parser("set-layout", help="edit layout notes, usage, name, or condition")
    p.add_argument("address")
    p.add_argument("--chips", default="all")
    p.add_argument("--layout", help="layout name when several layouts apply to a chip")
    p.add_argument("--name")
    p.add_argument("--when")
    p.add_argument("--notes")
    p.add_argument("--usage")
    p.set_defaults(func=cmd_set_layout)

    p = sub.add_parser("add-field", help="add a field to one or more chip layouts")
    p.add_argument("address")
    p.add_argument("--chips", default="all")
    p.add_argument("--layout")
    p.add_argument("--symbol")
    p.add_argument("--name", required=True)
    p.add_argument("--bits", required=True, help="e.g. 15:13,11")
    p.add_argument("--read", required=True, choices=sorted(READ_CODES))
    p.add_argument("--write", required=True, choices=sorted(WRITE_CODES))
    p.add_argument("--summary")
    p.add_argument("--description")
    p.set_defaults(func=cmd_add_field)

    p = sub.add_parser("set-field", help="edit a field by symbol, name, or bit range")
    p.add_argument("address")
    p.add_argument("field", help="symbol, name, or bit range")
    p.add_argument("--chips", default="all")
    p.add_argument("--layout")
    p.add_argument("--symbol")
    p.add_argument("--name")
    p.add_argument("--bits")
    p.add_argument("--read", choices=sorted(READ_CODES))
    p.add_argument("--write", choices=sorted(WRITE_CODES))
    p.add_argument("--summary")
    p.add_argument("--description")
    p.set_defaults(func=cmd_set_field)

    p = sub.add_parser("remove-field", help="remove a field from chip layouts")
    p.add_argument("address")
    p.add_argument("field")
    p.add_argument("--chips", default="all")
    p.add_argument("--layout")
    p.set_defaults(func=cmd_remove_field)

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
