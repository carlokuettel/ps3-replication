"""Compile the replication report (report/report.tex) to PDF.

Usage (from the ps3-replication folder):
    python compile_report.py

Runs pdflatex twice (so that table/figure references are correct), removes the
LaTeX helper files and, if LIVIO_ID is filled in below, saves a copy of the PDF
with the OLAT file name.

Requires a LaTeX distribution with pdflatex (e.g. MiKTeX). Run the notebook
(replication.ipynb, "Run All") first, so that all tables and figures exist.
"""

import shutil
import subprocess
import sys
from pathlib import Path

LIVIO_ID = ""  # e.g. "21123456" -> then a copy with the OLAT file name is created

STUDENT_IDS = ["21714316", "21735634", "14923148"]

REPORT_DIR = Path(__file__).resolve().parent / "report"
TEX_FILE = "report.tex"


def main():
    if shutil.which("pdflatex") is None:
        sys.exit("pdflatex not found. Install MiKTeX (miktex.org) and restart the terminal.")
    if not (REPORT_DIR / TEX_FILE).exists():
        sys.exit(f"{REPORT_DIR / TEX_FILE} not found.")

    for run in (1, 2):
        print(f"pdflatex run {run}/2 ...")
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", TEX_FILE],
            cwd=REPORT_DIR, capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if result.returncode != 0:
            # show the LaTeX error message (lines starting with "!") and some context
            lines = result.stdout.splitlines()
            errors = [i for i, line in enumerate(lines) if line.startswith("!")]
            for i in errors[:3]:
                print("\n".join(lines[i:i + 4]))
            sys.exit(f"LaTeX error – see {REPORT_DIR / 'report.log'} for details.")

    for ext in (".aux", ".log", ".out"):
        (REPORT_DIR / f"report{ext}").unlink(missing_ok=True)

    pdf = REPORT_DIR / "report.pdf"
    print(f"Done: {pdf}")

    if LIVIO_ID:
        olat_name = "_".join(STUDENT_IDS + [LIVIO_ID]) + "_PS3.pdf"
        shutil.copy(pdf, REPORT_DIR / olat_name)
        print(f"Copy for OLAT: {REPORT_DIR / olat_name}")


if __name__ == "__main__":
    main()
