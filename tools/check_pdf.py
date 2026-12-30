#!/usr/bin/env python3
"""Verify a rendered PDF's text layer before sending it.

Implements `render`'s `[TEXT-LAYER]` check from `skills/render/REFERENCE.md`:

  - Computes SHA-256 so a rebuilt PDF can be checked against `--previous-hash`.
  - Extracts text via `pdftotext -enc UTF-8` when installed, or a stdlib-only
    PDF stream + ToUnicode CMap fallback when `pdftotext` is unavailable (or
    when `--no-pdftotext` is passed).
  - Fails when extracted text is empty.
  - Fails when ligature codepoints U+FB00..U+FB04 appear in extracted text.
  - Fails when no U+2022 bullet character appears (unless `--no-bullets`).
  - Fails when page count exceeds `--max-pages N` (when supplied).
  - Fails when any `--expect PHRASE` is missing (case-insensitive, whitespace-collapsed).

    python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_pdf.py" <file.pdf> [...]

Stdlib only. Exit codes: 0 pass, 1 findings reported, 2 usage or unreadable PDF.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import zlib
from pathlib import Path

BULLET = "\u2022"
LIGATURES = {
    "\ufb00": "ff",
    "\ufb01": "fi",
    "\ufb02": "fl",
    "\ufb03": "ffi",
    "\ufb04": "ffl",
}

BT_ET = re.compile(rb"\bBT\b(.*?)\bET\b", re.S)
BFCHAR = re.compile(rb"beginbfchar\s*(.*?)\s*endbfchar", re.S)
BFRANGE = re.compile(rb"beginbfrange\s*(.*?)\s*endbfrange", re.S)
HEX_PAIR = re.compile(rb"<([0-9A-Fa-f\s]+)>\s*<([0-9A-Fa-f\s]+)>")
RANGE_ENTRY = re.compile(
    rb"<([0-9A-Fa-f\s]+)>\s*<([0-9A-Fa-f\s]+)>\s*(?:<([0-9A-Fa-f\s]+)>|\[(.*?)\])",
    re.S,
)
HEX_TOKEN = re.compile(rb"<([0-9A-Fa-f\s]+)>")
PAGE_OBJ = re.compile(rb"/Type\s*/Page\b(?!s)")
PAGES_COUNT = re.compile(rb"/Type\s*/Pages\b[^>]*?/Count\s+(\d+)", re.S)


def _iter_streams(data: bytes) -> list[tuple[bytes, bytes]]:
    """Return [(dict_bytes, decoded_stream_bytes)] for each PDF stream."""
    out: list[tuple[bytes, bytes]] = []
    pos = 0
    while True:
        idx = data.find(b"stream", pos)
        if idx == -1:
            break
        # Reject matches inside words like "endstream" or "/Bitstream".
        if idx > 0 and data[idx - 1 : idx].isalnum():
            pos = idx + 6
            continue
        after = idx + 6
        if data[after : after + 2] == b"\r\n":
            start = after + 2
        elif data[after : after + 1] == b"\n":
            start = after + 1
        elif data[after : after + 1] == b"\r":
            start = after + 1
        else:
            pos = after
            continue

        end = data.find(b"endstream", start)
        if end == -1:
            break
        raw = data[start:end]
        if raw.endswith(b"\r\n"):
            raw = raw[:-2]
        elif raw.endswith((b"\n", b"\r")):
            raw = raw[:-1]

        header_start = data.rfind(b"<<", max(0, idx - 1024), idx)
        header = data[header_start:idx] if header_start != -1 else b""
        if b"/FlateDecode" in header or b"/Fl " in header:
            try:
                decoded = zlib.decompress(raw)
            except zlib.error:
                decoded = b""
        else:
            decoded = raw
        out.append((header, decoded))
        pos = end + 9
    return out


def _hex_to_bytes(raw_hex: bytes) -> bytes:
    cleaned = re.sub(rb"\s+", b"", raw_hex)
    if len(cleaned) % 2 == 1:
        cleaned += b"0"
    return bytes.fromhex(cleaned.decode("ascii"))


def _decode_utf16_hex(raw_hex: bytes) -> str:
    b = _hex_to_bytes(raw_hex)
    if len(b) == 1:
        return b.decode("latin-1")
    return b.decode("utf-16-be", errors="replace")


def _parse_cmap(stream: bytes) -> dict[bytes, str]:
    cmap: dict[bytes, str] = {}
    for block in BFCHAR.findall(stream):
        for src_hex, dst_hex in HEX_PAIR.findall(block):
            cmap[_hex_to_bytes(src_hex)] = _decode_utf16_hex(dst_hex)
    for block in BFRANGE.findall(stream):
        for start_hex, end_hex, dst_hex, arr_body in RANGE_ENTRY.findall(block):
            start_b = _hex_to_bytes(start_hex)
            end_b = _hex_to_bytes(end_hex)
            width = len(start_b)
            start_i = int.from_bytes(start_b, "big")
            end_i = int.from_bytes(end_b, "big")
            if dst_hex:
                dst_b = _hex_to_bytes(dst_hex)
                dst_width = len(dst_b)
                dst_i = int.from_bytes(dst_b, "big")
                for code in range(start_i, min(end_i, start_i + 4096) + 1):
                    key = code.to_bytes(width, "big")
                    val_b = (dst_i + (code - start_i)).to_bytes(dst_width, "big")
                    cmap[key] = val_b.decode("utf-16-be", errors="replace")
            elif arr_body:
                for offset, target_hex in enumerate(HEX_TOKEN.findall(arr_body)):
                    code = start_i + offset
                    if code > end_i:
                        break
                    cmap[code.to_bytes(width, "big")] = _decode_utf16_hex(target_hex)
    return cmap


def _decode_pdf_bytes(raw: bytes, cmap: dict[bytes, str], max_key: int) -> str:
    if not raw:
        return ""
    if cmap:
        out: list[str] = []
        i = 0
        n = len(raw)
        while i < n:
            matched = False
            for length in range(min(max_key, n - i), 0, -1):
                chunk = raw[i : i + length]
                if chunk in cmap:
                    out.append(cmap[chunk])
                    i += length
                    matched = True
                    break
            if not matched:
                out.append(raw[i : i + 1].decode("cp1252", errors="replace"))
                i += 1
        return "".join(out)
    if raw.startswith(b"\xfe\xff"):
        return raw[2:].decode("utf-16-be", errors="replace")
    return raw.decode("cp1252", errors="replace")


def _read_literal_string(buf: bytes, start: int) -> tuple[bytes, int]:
    """Read a PDF `(...)` string starting at `buf[start] == b'('`."""
    out = bytearray()
    i = start + 1
    depth = 1
    n = len(buf)
    escapes = {
        ord("n"): b"\n",
        ord("r"): b"\r",
        ord("t"): b"\t",
        ord("b"): b"\b",
        ord("f"): b"\f",
        ord("("): b"(",
        ord(")"): b")",
        ord("\\"): b"\\",
    }
    while i < n and depth > 0:
        ch = buf[i]
        if ch == ord("\\") and i + 1 < n:
            nxt = buf[i + 1]
            if nxt in escapes:
                out.extend(escapes[nxt])
                i += 2
            elif nxt in (ord("\r"), ord("\n")):
                if nxt == ord("\r") and i + 2 < n and buf[i + 2] == ord("\n"):
                    i += 3
                else:
                    i += 2
            elif ord("0") <= nxt <= ord("7"):
                oct_digits = buf[i + 1 : i + 4]
                m = re.match(rb"[0-7]{1,3}", oct_digits)
                assert m is not None
                out.append(int(m.group(0), 8) & 0xFF)
                i += 1 + len(m.group(0))
            else:
                out.append(nxt)
                i += 2
        elif ch == ord("("):
            depth += 1
            out.append(ch)
            i += 1
        elif ch == ord(")"):
            depth -= 1
            if depth > 0:
                out.append(ch)
            i += 1
        else:
            out.append(ch)
            i += 1
    return bytes(out), i


def _extract_bt_text(block: bytes, cmap: dict[bytes, str], max_key: int) -> str:
    pieces: list[str] = []
    operands: list[object] = []
    i = 0
    n = len(block)
    while i < n:
        ch = block[i]
        if ch in b" \t\r\n\f\x00":
            i += 1
        elif ch == ord("%"):
            end = block.find(b"\n", i)
            i = n if end == -1 else end + 1
        elif ch == ord("("):
            raw, i = _read_literal_string(block, i)
            operands.append(raw)
        elif ch == ord("<") and block[i + 1 : i + 2] != b"<":
            end = block.find(b">", i + 1)
            if end == -1:
                break
            operands.append(_hex_to_bytes(block[i + 1 : end]))
            i = end + 1
        elif ch == ord("["):
            arr: list[bytes] = []
            i += 1
            while i < n and block[i] != ord("]"):
                c = block[i]
                if c == ord("("):
                    raw, i = _read_literal_string(block, i)
                    arr.append(raw)
                elif c == ord("<") and block[i + 1 : i + 2] != b"<":
                    end = block.find(b">", i + 1)
                    if end == -1:
                        i = n
                        break
                    arr.append(_hex_to_bytes(block[i + 1 : end]))
                    i = end + 1
                else:
                    i += 1
            if i < n and block[i] == ord("]"):
                i += 1
            operands.append(arr)
        else:
            # Read bare token / operator.
            start = i
            while i < n and block[i] not in b" \t\r\n\f\x00()<>[]{}/%":
                i += 1
            if i == start:
                i += 1
                continue
            tok = block[start:i]
            if tok in (b"Tj", b"'", b'"'):
                if operands and isinstance(operands[-1], bytes):
                    pieces.append(_decode_pdf_bytes(operands[-1], cmap, max_key))
                    if tok in (b"'", b'"'):
                        pieces.append("\n")
                operands.clear()
            elif tok == b"TJ":
                if operands and isinstance(operands[-1], list):
                    for item in operands[-1]:
                        pieces.append(_decode_pdf_bytes(item, cmap, max_key))
                operands.clear()
            elif tok in (b"Td", b"TD", b"T*", b"Tm"):
                pieces.append("\n")
                operands.clear()
            elif tok in (b"Tf", b"Tc", b"Tw", b"Tz", b"TL", b"Tr", b"Ts", b"BT", b"ET"):
                operands.clear()
    return "".join(pieces)


def _count_pages_stdlib(data: bytes) -> int:
    count = len(PAGE_OBJ.findall(data))
    if count > 0:
        return count
    totals = [int(m) for m in PAGES_COUNT.findall(data)]
    return max(totals) if totals else 0


def _extract_stdlib(data: bytes) -> tuple[str, int]:
    streams = _iter_streams(data)
    cmap: dict[bytes, str] = {}
    for _, content in streams:
        if b"begincmap" in content or b"beginbfchar" in content or b"beginbfrange" in content:
            cmap.update(_parse_cmap(content))
    max_key = max((len(k) for k in cmap), default=0)

    chunks: list[str] = []
    for _, content in streams:
        for block in BT_ET.findall(content):
            text = _extract_bt_text(block, cmap, max_key)
            if text:
                chunks.append(text)
    return "\n".join(chunks), _count_pages_stdlib(data)


def _extract_pdftotext(pdf_path: Path, data: bytes) -> tuple[str, int]:
    proc = subprocess.run(
        ["pdftotext", "-enc", "UTF-8", str(pdf_path), "-"],
        capture_output=True,
        timeout=60,
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"pdftotext failed (exit {proc.returncode}): {err}")
    text = proc.stdout.decode("utf-8", errors="replace")
    pages = text.count("\x0c")
    if pages == 0:
        pages = _count_pages_stdlib(data)
    return text, pages


def _ligature_snippet(text: str, ch: str) -> str:
    idx = text.find(ch)
    if idx == -1:
        return ""
    start = max(0, idx - 12)
    end = min(len(text), idx + 13)
    return " ".join(text[start:end].split())


def check_pdf(
    pdf_path: Path,
    *,
    require_bullets: bool,
    max_pages: int | None,
    expect: list[str],
    previous_hash: str | None,
    use_pdftotext: bool,
) -> tuple[list[str], list[str]]:
    data = pdf_path.read_bytes()
    if not data.startswith(b"%PDF-"):
        raise ValueError(f"{pdf_path}: file does not start with %PDF- header")

    sha256 = hashlib.sha256(data).hexdigest()
    if use_pdftotext:
        text, pages = _extract_pdftotext(pdf_path, data)
        extractor = "pdftotext"
    else:
        text, pages = _extract_stdlib(data)
        extractor = "stdlib"

    bullet_count = text.count(BULLET)
    info = [
        f"sha256: {sha256[:12]}",
        f"pages: {pages}",
        f"extractor: {extractor}",
        f"bullets (U+2022): {bullet_count}",
    ]
    findings: list[str] = []

    if previous_hash and sha256.lower().startswith(previous_hash.lower()):
        findings.append(
            f"{pdf_path}: sha256 {sha256[:12]} matches --previous-hash {previous_hash!r}; "
            "output was not rebuilt."
        )

    if not text.strip():
        findings.append(
            f"{pdf_path}: extracted text is empty (scanned/image PDF or unreadable font encoding)."
        )
        return findings, info

    for ch, ascii_equiv in LIGATURES.items():
        count = text.count(ch)
        if count:
            code = f"U+{ord(ch):04X}"
            snippet = _ligature_snippet(text, ch)
            findings.append(
                f"{pdf_path}: found {count}x {code} ({ascii_equiv!r} ligature) near {snippet!r}; "
                "set `font-variant-ligatures: none`."
            )

    if require_bullets and bullet_count == 0:
        findings.append(
            f"{pdf_path}: no U+2022 ({BULLET}) bullet character in text layer; "
            "list markers may be vector-only (pass --no-bullets for prose-only PDFs)."
        )

    if max_pages is not None and pages > max_pages:
        findings.append(f"{pdf_path}: page count {pages} exceeds --max-pages {max_pages}.")

    folded = " ".join(text.split()).lower()
    for phrase in expect:
        needle = " ".join(phrase.split()).lower()
        if needle and needle not in folded:
            findings.append(f"{pdf_path}: expected phrase {phrase!r} not found in extracted text.")

    return findings, info


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(
        description="Verify a rendered PDF's text layer for ligatures, bullets, page count, and stale hashes."
    )
    ap.add_argument("pdfs", nargs="+", type=Path, help="PDF file path(s) to check.")
    ap.add_argument(
        "--no-bullets",
        action="store_true",
        help="Do not require U+2022 bullets (for cover letters or prose-only PDFs).",
    )
    ap.add_argument("--max-pages", type=int, default=None, help="Maximum allowed page count.")
    ap.add_argument(
        "--expect",
        action="append",
        default=[],
        help="Required phrase in extracted text (case-insensitive; repeatable).",
    )
    ap.add_argument(
        "--previous-hash",
        default=None,
        help="Fail if SHA-256 starts with this hash (detects stale outputs).",
    )
    ap.add_argument(
        "--no-pdftotext",
        action="store_true",
        help="Force the stdlib-only fallback extractor even when pdftotext is installed.",
    )
    args = ap.parse_args(argv)

    if args.max_pages is not None and args.max_pages < 1:
        print("error: --max-pages must be at least 1", file=sys.stderr)
        return 2

    use_pdftotext = (not args.no_pdftotext) and shutil.which("pdftotext") is not None

    for pdf_path in args.pdfs:
        if not pdf_path.is_file():
            print(f"error: no PDF file at {pdf_path}", file=sys.stderr)
            return 2

    total_findings = 0
    for pdf_path in args.pdfs:
        print(pdf_path)
        try:
            findings, info = check_pdf(
                pdf_path,
                require_bullets=not args.no_bullets,
                max_pages=args.max_pages,
                expect=args.expect,
                previous_hash=args.previous_hash,
                use_pdftotext=use_pdftotext,
            )
        except (OSError, ValueError, RuntimeError) as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        for line in info:
            print(f"  info: {line}")
        if findings:
            total_findings += len(findings)
            for item in findings:
                print(f"  ✗ {item}")
        else:
            print("  ok")

    if total_findings:
        print(f"\ncheck_pdf: FAIL ({total_findings} findings)")
        return 1
    print("\ncheck_pdf: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
