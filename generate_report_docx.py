#!/usr/bin/env python3
"""
Simple markdown -> docx converter for the FINAL_YEAR_PROJECT_REPORT.md

Usage:
  python3 generate_report_docx.py input.md output.docx

This script makes a basic conversion using python-docx. It does not perform
full markdown formatting (no tables, code blocks are inserted as plain text),
but it produces a .docx suitable for final adjustments in Word or LibreOffice.
"""
import sys
from docx import Document
from docx.shared import Pt


def convert(md_path: str, docx_path: str) -> None:
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    doc = Document()
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    for line in lines:
        stripped = line.rstrip('\n')
        if stripped.startswith('# '):
            p = doc.add_paragraph()
            run = p.add_run(stripped[2:].strip())
            run.bold = True
            run.font.size = Pt(16)
        elif stripped.startswith('## '):
            p = doc.add_paragraph()
            run = p.add_run(stripped[3:].strip())
            run.bold = True
            run.font.size = Pt(14)
        elif stripped.startswith('### '):
            p = doc.add_paragraph()
            run = p.add_run(stripped[4:].strip())
            run.bold = True
            run.font.size = Pt(13)
        else:
            doc.add_paragraph(stripped)

    doc.save(docx_path)


def main(argv):
    if len(argv) < 3:
        print("Usage: python3 generate_report_docx.py input.md output.docx")
        return 1
    convert(argv[1], argv[2])
    print(f"Wrote {argv[2]}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
