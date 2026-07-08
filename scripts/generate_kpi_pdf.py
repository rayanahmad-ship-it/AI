from __future__ import annotations

import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "analyzing_and_verifying_kpis_study_guide.md"
OUTPUT = ROOT / "output" / "analyzing_and_verifying_kpis_study_guide.pdf"


def convert_inline_markup(text: str) -> str:
    escaped = html.escape(text.strip())
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped)
    return escaped


def flush_paragraph(buffer: list[str], story: list, style: ParagraphStyle) -> None:
    if not buffer:
        return
    paragraph_text = "<br/>".join(convert_inline_markup(line) for line in buffer if line.strip())
    if paragraph_text:
        story.append(Paragraph(paragraph_text, style))
        story.append(Spacer(1, 4 * mm))
    buffer.clear()


def flush_bullets(buffer: list[str], story: list, bullet_style: ParagraphStyle) -> None:
    if not buffer:
        return
    items = [
        ListItem(Paragraph(convert_inline_markup(line), bullet_style))
        for line in buffer
        if line.strip()
    ]
    if items:
        story.append(
            ListFlowable(
                items,
                bulletType="bullet",
                bulletFontName="Helvetica",
                bulletFontSize=10,
                leftIndent=16,
            )
        )
        story.append(Spacer(1, 4 * mm))
    buffer.clear()


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="GuideTitle",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=28,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#163a5f"),
            spaceAfter=10 * mm,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideSubtitle",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=18,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#2f5f8f"),
            spaceAfter=8 * mm,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideH2",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=19,
            textColor=colors.HexColor("#163a5f"),
            spaceBefore=4 * mm,
            spaceAfter=3 * mm,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideH3",
            parent=styles["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=colors.HexColor("#274d78"),
            spaceBefore=2 * mm,
            spaceAfter=2 * mm,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            spaceAfter=0,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideBullet",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=14,
            leftIndent=0,
            spaceAfter=0,
        )
    )
    return styles


def parse_markdown(path: Path):
    styles = build_styles()
    story = []
    paragraph_buffer: list[str] = []
    bullet_buffer: list[str] = []

    def flush_all() -> None:
        flush_paragraph(paragraph_buffer, story, styles["GuideBody"])
        flush_bullets(bullet_buffer, story, styles["GuideBullet"])

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.rstrip()

        if not line.strip():
            flush_all()
            continue

        if line.startswith("# "):
            flush_all()
            story.append(Spacer(1, 12 * mm))
            story.append(Paragraph(convert_inline_markup(line[2:]), styles["GuideTitle"]))
            continue

        if line.startswith("## "):
            flush_all()
            story.append(Paragraph(convert_inline_markup(line[3:]), styles["GuideH2"]))
            continue

        if line.startswith("### "):
            flush_all()
            story.append(Paragraph(convert_inline_markup(line[4:]), styles["GuideH3"]))
            continue

        if line.startswith("- "):
            flush_paragraph(paragraph_buffer, story, styles["GuideBody"])
            bullet_buffer.append(line[2:])
            continue

        if bullet_buffer:
            flush_bullets(bullet_buffer, story, styles["GuideBullet"])

        paragraph_buffer.append(line)

    flush_all()
    return story


def add_page_number(canvas, doc) -> None:
    page_number = canvas.getPageNumber()
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(colors.HexColor("#5d6d7e"))
    canvas.drawRightString(195 * mm, 10 * mm, f"Page {page_number}")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    story = parse_markdown(SOURCE)
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
        title="Analyzing and Verifying KPIs Study Guide",
        author="Cursor AI",
    )
    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Generated PDF at {OUTPUT}")


if __name__ == "__main__":
    main()
