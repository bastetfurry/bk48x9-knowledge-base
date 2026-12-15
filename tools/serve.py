#!/usr/bin/env python3
"""Serve the repository and its small browser editor with UTF-8 text responses."""

from __future__ import annotations

import argparse
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

import regtool

ROOT = Path(__file__).resolve().parent.parent
EDIT_LOCK = threading.Lock()
MAX_BODY = 10_000_000


def validate_registers_and_pages(
    registers: dict, pages: dict
) -> tuple[list[str], list[str]]:
    reg_errors, reg_warnings = regtool.validate(registers)
    page_errors, page_warnings = regtool.validate_pages(
        pages, registers.get("chips", []) if isinstance(registers, dict) else []
    )
    errors = [f"registers: {e}" for e in reg_errors] + [f"pages: {e}" for e in page_errors]
    warnings = reg_warnings + page_warnings
    return errors, warnings


class Utf8Handler(SimpleHTTPRequestHandler):
    def guess_type(self, path):
        content_type = super().guess_type(path)
        if str(path).lower().endswith(".md"):
            return "text/plain; charset=utf-8"
        if content_type.startswith("text/") or content_type == "application/json":
            return f"{content_type}; charset=utf-8"
        return content_type

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_editor(self) -> None:
        try:
            body = (ROOT / "tools" / "editor.html").read_bytes()
        except OSError as exc:
            self.send_json(500, {"ok": False, "errors": [str(exc)]})
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        if length <= 0 or length > MAX_BODY:
            raise ValueError("Invalid request body size")
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/data":
            try:
                data = regtool.load_data()
            except Exception as exc:
                self.send_json(500, {"ok": False, "errors": [str(exc)]})
                return
            self.send_json(200, {"ok": True, "data": data})
            return
        if path == "/api/pages":
            try:
                pages = regtool.load_pages()
            except Exception as exc:
                self.send_json(500, {"ok": False, "errors": [str(exc)]})
                return
            self.send_json(200, {"ok": True, "pages": pages})
            return
        if path == "/editor":
            self.send_editor()
            return
        super().do_GET()

    def do_POST(self):
        path = urlsplit(self.path).path
        if path not in {"/api/data", "/api/pages", "/api/save"}:
            self.send_json(404, {"ok": False, "errors": ["Not found"]})
            return
        try:
            payload = self.read_json()
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            self.send_json(400, {"ok": False, "errors": [f"Invalid request: {exc}"]})
            return

        try:
            if path == "/api/data":
                errors, warnings = regtool.validate(payload)
                if errors:
                    self.send_json(400, {"ok": False, "errors": errors, "warnings": warnings})
                    return
                with EDIT_LOCK:
                    regtool.save_data(payload)
                    data = regtool.load_data()
                    pages = regtool.load_pages()
                    regtool.build_docs(data, pages_data=pages)
                self.send_json(200, {"ok": True, "data": data, "warnings": warnings})
                return

            if path == "/api/pages":
                data = regtool.load_data()
                errors, warnings = regtool.validate_pages(payload, data.get("chips", []))
                if errors:
                    self.send_json(400, {"ok": False, "errors": errors, "warnings": warnings})
                    return
                with EDIT_LOCK:
                    regtool.save_pages(payload, data.get("chips", []))
                    data = regtool.load_data()
                    pages = regtool.load_pages()
                    regtool.build_docs(data, pages_data=pages)
                self.send_json(200, {"ok": True, "pages": pages, "warnings": warnings})
                return

            if not isinstance(payload, dict) or "registers" not in payload or "pages" not in payload:
                self.send_json(
                    400,
                    {"ok": False, "errors": ["Body must contain registers and pages"]},
                )
                return
            errors, warnings = validate_registers_and_pages(payload["registers"], payload["pages"])
            if errors:
                self.send_json(400, {"ok": False, "errors": errors, "warnings": warnings})
                return
            with EDIT_LOCK:
                regtool.save_data(payload["registers"])
                normalized_registers = regtool.load_data()
                regtool.save_pages(payload["pages"], normalized_registers.get("chips", []))
                pages = regtool.load_pages()
                regtool.build_docs(normalized_registers, pages_data=pages)
            self.send_json(
                200,
                {
                    "ok": True,
                    "data": normalized_registers,
                    "pages": pages,
                    "warnings": warnings,
                },
            )
        except Exception as exc:
            self.send_json(400, {"ok": False, "errors": [str(exc)]})


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", nargs="?", type=int, default=8100)
    args = parser.parse_args()
    handler = partial(Utf8Handler, directory=str(ROOT))
    server = ThreadingHTTPServer(("0.0.0.0", args.port), handler)
    print(f"Serving {ROOT} at http://localhost:{args.port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
