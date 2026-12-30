#!/usr/bin/env python3
"""Tier 3e — the PDF text-layer checker. No model, no network, no dependencies.

Pins `tools/check_pdf.py` on synthetic `%PDF-1.4` fixtures (with ToUnicode CMap
and optional FlateDecode compression). Runs every case through the stdlib-only
fallback (`--no-pdftotext`) and, when `pdftotext` is installed on the host,
also through `pdftotext` to confirm both extractors agree.

Run:  python3 evals/pdf_checker_checks.py
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "check_pdf.py"


class Report:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.checks = 0

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.checks += 1
        if not ok:
            self.failures.append(f"{name}: {detail}" if detail else name)
        return ok

    def summary(self) -> int:
        print(f"\n{self.checks} checks run.")
        if not self.failures:
            print("pdf checker: PASS")
            return 0
        print(f"pdf checker: FAIL ({len(self.failures)})\n")
        for f in self.failures:
            print(f"  ✗ {f}")
        return 1


def make_pdf(
    content_cmds: str,
    cmap_entries: list[tuple[str, str]],
    *,
    pages: int = 1,
    compress: bool = False,
) -> bytes:
    cmap = (
        "/CIDInit /ProcSet findresource begin\n"
        "12 dict begin begincmap\n"
        "/CMapType 2 def\n"
        "1 begincodespacerange\n<00> <FF>\nendcodespacerange\n"
        f"{len(cmap_entries)} beginbfchar\n"
        + "\n".join(f"<{k}> <{v}>" for k, v in cmap_entries)
        + "\nendbfchar\nendcmap\nend\nend\n"
    ).encode("ascii")
    stream = content_cmds.encode("latin-1")
    if compress:
        cmap_data = zlib.compress(cmap)
        cmap_hdr = f"<< /Filter /FlateDecode /Length {len(cmap_data)} >>".encode("ascii")
        stream_data = zlib.compress(stream)
        stream_hdr = f"<< /Filter /FlateDecode /Length {len(stream_data)} >>".encode("ascii")
    else:
        cmap_data = cmap
        cmap_hdr = f"<< /Length {len(cmap_data)} >>".encode("ascii")
        stream_data = stream
        stream_hdr = f"<< /Length {len(stream_data)} >>".encode("ascii")

    page_ids = list(range(6, 6 + pages))
    kids = " ".join(f"{i} 0 R" for i in page_ids)
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        f"<< /Type /Pages /Kids [{kids}] /Count {pages} >>".encode("ascii"),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /ToUnicode 4 0 R >>",
        cmap_hdr + b"\nstream\n" + cmap_data + b"\nendstream",
        stream_hdr + b"\nstream\n" + stream_data + b"\nendstream",
    ]
    for _ in page_ids:
        objs.append(
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            b"/Resources << /Font << /F1 3 0 R >> >> /Contents 5 0 R >>"
        )
    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for idx, obj in enumerate(objs, 1):
        offsets.append(len(out))
        out.extend(f"{idx} 0 obj\n".encode("ascii") + obj + b"\nendobj\n")
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode(
            "ascii"
        )
    )
    return bytes(out)


def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TOOL), *args],
        capture_output=True, text=True, timeout=60,
    )


def check_mode(r: Report, mode_flags: list[str], label: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        clean = d / "clean.pdf"
        clean_bytes = make_pdf(
            "BT /F1 12 Tf 72 720 Td <01> Tj ( PostgreSQL first floor) Tj ET",
            [("01", "2022")],
        )
        clean.write_bytes(clean_bytes)

        compressed = d / "compressed.pdf"
        compressed.write_bytes(
            make_pdf(
                "BT /F1 12 Tf 72 720 Td <01> Tj ( PostgreSQL pipeline) Tj ET",
                [("01", "2022")],
                compress=True,
            )
        )

        ligs = d / "ligatures.pdf"
        ligs.write_bytes(
            make_pdf(
                "BT /F1 12 Tf 72 720 Td <01> Tj ( o) Tj <02> Tj (ice ) Tj <03> Tj (rst) Tj ET",
                [("01", "2022"), ("02", "FB00"), ("03", "FB01")],
            )
        )

        no_bullet = d / "no-bullet.pdf"
        no_bullet.write_bytes(
            make_pdf("BT /F1 12 Tf 72 720 Td (Cover letter text for PostgreSQL.) Tj ET", [])
        )

        empty = d / "empty.pdf"
        empty.write_bytes(make_pdf("", []))

        two_pages = d / "two-pages.pdf"
        two_pages.write_bytes(
            make_pdf(
                "BT /F1 12 Tf 72 720 Td <01> Tj ( PostgreSQL) Tj ET",
                [("01", "2022")],
                pages=2,
            )
        )

        p = run_cli(str(clean), *mode_flags)
        r.check(f"[{label}] clean PDF with U+2022 exits 0", p.returncode == 0, p.stdout + p.stderr)

        p = run_cli(str(compressed), *mode_flags)
        r.check(f"[{label}] FlateDecode clean PDF exits 0", p.returncode == 0, p.stdout + p.stderr)

        p = run_cli(str(ligs), *mode_flags)
        r.check(
            f"[{label}] ligatures U+FB00 and U+FB01 fail and are named",
            p.returncode == 1 and "U+FB00" in p.stdout and "U+FB01" in p.stdout,
            p.stdout + p.stderr,
        )

        p = run_cli(str(no_bullet), *mode_flags)
        r.check(
            f"[{label}] PDF without U+2022 fails by default",
            p.returncode == 1 and "U+2022" in p.stdout,
            p.stdout + p.stderr,
        )
        p = run_cli(str(no_bullet), "--no-bullets", *mode_flags)
        r.check(
            f"[{label}] PDF without U+2022 passes with --no-bullets",
            p.returncode == 0,
            p.stdout + p.stderr,
        )

        p = run_cli(str(empty), *mode_flags)
        r.check(
            f"[{label}] empty text layer exits 1",
            p.returncode == 1 and "empty" in p.stdout,
            p.stdout + p.stderr,
        )

        p = run_cli(str(two_pages), "--max-pages", "2", *mode_flags)
        r.check(f"[{label}] 2-page PDF passes --max-pages 2", p.returncode == 0, p.stdout + p.stderr)
        p = run_cli(str(two_pages), "--max-pages", "1", *mode_flags)
        r.check(
            f"[{label}] 2-page PDF fails --max-pages 1",
            p.returncode == 1 and "page count 2 exceeds --max-pages 1" in p.stdout,
            p.stdout + p.stderr,
        )

        p = run_cli(str(clean), "--expect", "postgresql", *mode_flags)
        r.check(f"[{label}] --expect finds matching phrase", p.returncode == 0, p.stdout + p.stderr)
        p = run_cli(str(clean), "--expect", "Kubernetes", *mode_flags)
        r.check(
            f"[{label}] --expect fails when phrase is absent",
            p.returncode == 1 and "Kubernetes" in p.stdout,
            p.stdout + p.stderr,
        )

        digest = hashlib.sha256(clean_bytes).hexdigest()[:12]
        p = run_cli(str(clean), "--previous-hash", digest, *mode_flags)
        r.check(
            f"[{label}] --previous-hash fails when unchanged",
            p.returncode == 1 and "not rebuilt" in p.stdout,
            p.stdout + p.stderr,
        )
        p = run_cli(str(clean), "--previous-hash", "000000000000", *mode_flags)
        r.check(
            f"[{label}] --previous-hash passes when hash differs",
            p.returncode == 0,
            p.stdout + p.stderr,
        )


def check_errors(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        missing = Path(tmp) / "missing.pdf"
        r.check("missing PDF exits 2", run_cli(str(missing)).returncode == 2)
        not_pdf = Path(tmp) / "fake.pdf"
        not_pdf.write_text("not a pdf")
        r.check("non-PDF file exits 2", run_cli(str(not_pdf)).returncode == 2)


def main() -> int:
    print(f"pdf checker — {ROOT}\n")
    r = Report()
    check_mode(r, ["--no-pdftotext"], "stdlib")
    if shutil.which("pdftotext") is not None:
        check_mode(r, [], "pdftotext")
    check_errors(r)
    return r.summary()


if __name__ == "__main__":
    sys.exit(main())
