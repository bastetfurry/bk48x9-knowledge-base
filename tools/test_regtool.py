from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path

import regtool


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.data = regtool.load_data()

    def test_seed_is_valid(self):
        errors, warnings = regtool.validate(self.data)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_bits_and_mask(self):
        self.assertEqual(regtool.parse_bits("15:13,11"), [15, 14, 13, 11])
        self.assertEqual(regtool.format_bits([15, 14, 13, 11]), "15:13,11")
        self.assertEqual(regtool.bits_mask([15, 14, 13, 11]), 0xE800)
        with self.assertRaises(ValueError):
            regtool.parse_bits("3:5")
        with self.assertRaises(ValueError):
            regtool.parse_bits("1,1")

    def test_field_reset_formatting(self):
        self.assertEqual(regtool.extract_bits(0xABCD, [15, 14, 13, 12]), 0xA)
        self.assertEqual(regtool.extract_bits(0xABCD, [7, 6, 5, 4]), 0xC)
        self.assertEqual(regtool.field_reset_text(0xABCD, [15, 14, 13, 12]), "`0b1010`<br>`0xA`")
        self.assertEqual(regtool.field_reset_text(0x0001, [0]), "`0b1`<br>`0x1`")
        self.assertEqual(regtool.field_reset_text(None, [15, 14]), "—")

    def test_linkify_register_references(self):
        text = "min(REG_79, REG_46<10:0>), `REG_79`, REG_FF, REG_65 < it"
        linked = regtool.linkify_register_refs(text, "bk4819", self.data)
        self.assertIn("[REG_79](reg-79.md)", linked)
        self.assertIn("[REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1)", linked)
        self.assertIn("`REG_79`", linked)
        self.assertIn("REG_FF", linked)
        self.assertIn("[REG_65](reg-65.md) < it", linked)

        root_linked = regtool.linkify_register_refs(
            "REG_46<10:0>", "bk4819", self.data, prefix="bk4819/"
        )
        self.assertEqual(
            root_linked, "[REG_46&lt;10:0&gt;](bk4819/reg-46.md#field-bk4819-46-0-1)"
        )

        mini = {
            "schema": 1,
            "chips": ["bk4819"],
            "registers": [
                {
                    "address": 0x46,
                    "name": "Target",
                    "group": "Group",
                    "reset": {"bk4819": 0},
                    "layouts": [
                        {
                            "chips": ["bk4819"],
                            "fields": [
                                {
                                    "symbol": "TARGET",
                                    "name": "Target field",
                                    "bits": list(range(10, -1, -1)),
                                    "read": "rw",
                                    "write": "rw",
                                    "summary": "Target summary",
                                    "description": "Target description",
                                }
                            ],
                        }
                    ],
                },
                {
                    "address": 0x79,
                    "name": "Reference",
                    "group": "Group",
                    "reset": {"bk4819": 0},
                    "layouts": [
                        {
                            "chips": ["bk4819"],
                            "fields": [
                                {
                                    "symbol": "REF",
                                    "name": "Reference field",
                                    "bits": list(range(15, -1, -1)),
                                    "read": "rw",
                                    "write": "rw",
                                    "summary": "min(REG_79, REG_46<10:0>)",
                                    "description": "Different description",
                                }
                            ],
                        }
                    ],
                },
            ],
        }
        regs_by_addr = {reg["address"]: reg for reg in mini["registers"]}
        reg79 = regs_by_addr[0x79]
        doc = regtool.render_register_doc(mini, "bk4819", reg79, regs_by_addr)
        self.assertIn(
            "min([REG_79](reg-79.md), [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-0))",
            doc,
        )

    def test_prose_has_no_bare_register_bitfields(self):
        pattern = re.compile(r"(?<!REG_)(?<![0-9A-Za-z_])[0-9A-F]{2}<[0-9A-F:,\s]+>")
        for reg in self.data["registers"]:
            for layout in reg["layouts"]:
                texts = [layout.get("notes") or "", layout.get("usage") or ""]
                for field in layout["fields"]:
                    texts.extend(
                        field.get(key) or "" for key in ("summary", "description", "name")
                    )
                for text in texts:
                    self.assertIsNone(
                        pattern.search(text),
                        f"bare register bitfield in REG_{reg['address']:02X}: {text!r}",
                    )

    def test_pages_validate(self):
        pages = regtool.load_pages()
        errors, warnings = regtool.validate_pages(pages, self.data["chips"])
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

        bad = json.loads(json.dumps(pages))
        bad["pages"].append(dict(bad["pages"][0]))
        errors, _ = regtool.validate_pages(bad, self.data["chips"])
        self.assertTrue(any("duplicate slug" in error for error in errors))

        bad = json.loads(json.dumps(pages))
        bad["pages"][0]["slug"] = "Bad Slug"
        errors, _ = regtool.validate_pages(bad, self.data["chips"])
        self.assertTrue(any("slug must match" in error for error in errors))

        bad = json.loads(json.dumps(pages))
        bad["pages"][0]["link_chip"] = "bk9999"
        errors, _ = regtool.validate_pages(bad, self.data["chips"])
        self.assertTrue(any("unknown link_chip" in error for error in errors))

    def test_validation_catches_structural_errors(self):
        data = json.loads(json.dumps(self.data))
        data["registers"][0]["reset"]["bk4819"] = 0x10000
        errors, _ = regtool.validate(data)
        self.assertTrue(any("reset" in error for error in errors))

        data = json.loads(json.dumps(self.data))
        reg = next(r for r in data["registers"] if r["address"] == 0x30)
        first = reg["layouts"][0]["fields"][0]
        second = copy_field(first)
        second["symbol"] = "OVERLAP"
        second["name"] = "Overlap"
        reg["layouts"][0]["fields"].append(second)
        errors, _ = regtool.validate(data)
        self.assertTrue(any("claimed by both" in error for error in errors))

    def test_edit_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "registers.json"
            minimal = {
                "schema": 1,
                "chips": ["bk4819"],
                "registers": [
                    {
                        "address": 0,
                        "name": "Test register",
                        "group": "Test",
                        "reset": {"bk4819": 0},
                        "layouts": [{"chips": ["bk4819"], "fields": []}],
                    }
                ],
            }
            path.write_text(json.dumps(minimal), encoding="utf-8")
            self.assertEqual(
                regtool.main(
                    [
                        "--data",
                        str(path),
                        "add-field",
                        "0x00",
                        "--chips",
                        "bk4819",
                        "--symbol",
                        "TEST",
                        "--name",
                        "Test field",
                        "--bits",
                        "15:8",
                        "--read",
                        "rw",
                        "--write",
                        "rw",
                        "--summary",
                        "A test",
                    ]
                ),
                0,
            )
            self.assertEqual(
                regtool.main(
                    [
                        "--data",
                        str(path),
                        "set-field",
                        "0x00",
                        "TEST",
                        "--chips",
                        "bk4819",
                        "--read",
                        "status",
                        "--description",
                        "Long form",
                    ]
                ),
                0,
            )
            saved = regtool.load_data(path)
            field = saved["registers"][0]["layouts"][0]["fields"][0]
            self.assertEqual(field["bits"], [15, 14, 13, 12, 11, 10, 9, 8])
            self.assertEqual(field["read"], "status")
            self.assertEqual(field["description"], "Long form")

    def test_build_and_local_links(self):
        import posixpath

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "docs"
            regtool.build_docs(self.data, out)
            pages = regtool.load_pages()
            expected = {
                "index.md",
                "differences.md",
                "registers.json",
                *[f"{page['slug']}.md" for page in pages["pages"]],
            }
            for chip in self.data["chips"]:
                expected.add(f"{chip}/index.md")
                expected.add(f"{chip}/groups.md")
                expected.update(
                    f"{chip}/reg-{reg['address']:02X}.md"
                    for reg in self.data["registers"]
                )
            files = {
                path.relative_to(out).as_posix()
                for path in out.rglob("*")
                if path.is_file()
            }
            self.assertEqual(files, expected)

            markdown_files = sorted(out.rglob("*.md"))
            anchors: dict[str, set[str]] = {}
            for path in markdown_files:
                rel = path.relative_to(out).as_posix()
                text = path.read_text(encoding="utf-8")
                anchors[rel] = set(re.findall(r'<a id="([^"]+)"></a>', text))

            link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
            for path in markdown_files:
                rel = path.relative_to(out).as_posix()
                base_dir = posixpath.dirname(rel)
                text = path.read_text(encoding="utf-8")
                for target in link_re.findall(text):
                    if target.startswith(("http://", "https://")):
                        continue
                    if "#" in target:
                        page, anchor = target.split("#", 1)
                    else:
                        page, anchor = target, None
                    if not page:
                        resolved = rel
                    else:
                        resolved = posixpath.normpath(posixpath.join(base_dir, page))
                    self.assertIn(resolved, expected, f"{rel}: bad target {target}")
                    if resolved.endswith(".md") and anchor is not None:
                        self.assertIn(anchor, anchors[resolved], f"{rel}: missing anchor {target}")


def copy_field(field):
    return json.loads(json.dumps(field))


if __name__ == "__main__":
    unittest.main()
