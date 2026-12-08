
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)


def generate_pdf(report: str, sources: list[dict]) -> BytesIO:
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#183B66"),
        spaceAfter=20
    ))

    story = []

    for line in report.splitlines():
        line = line.strip()

        if not line:
            story.append(Spacer(1, 6))
            continue

        if line.startswith("# "):
            story.append(Paragraph(
                escape(line[2:]),
                styles["ReportTitle"]
            ))

        elif line.startswith("## "):
            story.append(Paragraph(
                escape(line[3:]),
                styles["Heading2"]
            ))

        elif line.startswith("### "):
            story.append(Paragraph(
                escape(line[4:]),
                styles["Heading3"]
            ))

        elif line.startswith(("- ", "* ")):
            story.append(Paragraph(
                "• " + escape(line[2:]),
                styles["BodyText"]
            ))

        else:
            story.append(Paragraph(
                escape(line),
                styles["BodyText"]
            ))

        story.append(Spacer(1, 5))

    story.append(Spacer(1, 20))
    story.append(HRFlowable(width="100%", color=colors.grey))
    story.append(Spacer(1, 12))

    story.append(Paragraph(
        "Références bibliographiques",
        styles["Heading1"]
    ))

    for source in sources:
        source_id = escape(str(source.get("id", "")))
        title = escape(str(source.get("title", "Source")))
        url = escape(str(source.get("url", "")))
        score = escape(str(source.get("credibility_score", "N/A")))
        category = escape(str(source.get("category", "Unknown")))

        link = (
            f'<link href="{url}" color="blue">{url}</link>'
            if url.startswith(("https://", "http://"))
            else "URL indisponible"
        )

        story.append(Paragraph(
            f"<b>[{source_id}] {title}</b><br/>"
            f"Catégorie : {category} | "
            f"Score indicatif : {score}/100<br/>"
            f"{link}",
            styles["BodyText"]
        ))

        story.append(Spacer(1, 10))

    document.build(story)

    buffer.seek(0)
    return buffer
