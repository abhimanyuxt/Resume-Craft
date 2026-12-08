
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
    KeepTogether
)


# ---------------- COLORS ----------------

NAVY = colors.HexColor("#1F3A5F")
GREY = colors.HexColor("#555555")
LIGHT_GREY = colors.HexColor("#DDDDDD")


# ---------------- HELPER FUNCTIONS ----------------

def safe_text(value):
    """Safely format text for ReportLab Paragraph."""
    if value is None:
        return ""

    return escape(str(value)).replace("\n", "<br/>")


def add_section(content, title, styles):

    content.append(Spacer(1, 8))

    content.append(
        Paragraph(title.upper(), styles["section"])
    )

    content.append(
        HRFlowable(
            width="100%",
            thickness=0.8,
            color=LIGHT_GREY,
            spaceAfter=6
        )
    )


# ---------------- PDF GENERATOR ----------------

def create_pdf(resume_data):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=f'{resume_data.get("name", "Resume")} - Resume',
        author=resume_data.get("name", "")
    )

    base = getSampleStyleSheet()

    styles = {

        "name": ParagraphStyle(
            "Name",
            parent=base["Title"],
            fontSize=23,
            leading=28,
            textColor=NAVY,
            alignment=TA_CENTER,
            spaceAfter=4
        ),

        "job": ParagraphStyle(
            "Job",
            parent=base["Normal"],
            fontSize=11,
            leading=15,
            alignment=TA_CENTER,
            textColor=GREY,
            spaceAfter=8
        ),

        "contact": ParagraphStyle(
            "Contact",
            parent=base["Normal"],
            fontSize=8.5,
            leading=13,
            alignment=TA_CENTER,
            textColor=GREY
        ),

        "section": ParagraphStyle(
            "Section",
            parent=base["Heading2"],
            fontSize=11,
            leading=14,
            textColor=NAVY,
            spaceBefore=5,
            spaceAfter=4
        ),

        "normal": ParagraphStyle(
            "NormalCustom",
            parent=base["Normal"],
            fontSize=9,
            leading=13,
            textColor=GREY,
            spaceAfter=3
        ),

        "subheading": ParagraphStyle(
            "Subheading",
            parent=base["Normal"],
            fontSize=9.5,
            leading=13,
            textColor=colors.black,
            spaceAfter=2
        )
    }

    content = []

    # ---------------- PERSONAL INFORMATION ----------------

    name = safe_text(resume_data.get("name"))

    content.append(
        Paragraph(name, styles["name"])
    )

    content.append(
        Paragraph(
            safe_text(resume_data.get("professional_title")),
            styles["job"]
        )
    )

    contacts = []

    for field in ["email", "phone", "location"]:
        value = resume_data.get(field)

        if value:
            contacts.append(safe_text(value))

    linkedin = resume_data.get("linkedin")

    if linkedin:
        linkedin = escape(str(linkedin), {'"': '&quot;'})
        contacts.append(
            f'<link href="{linkedin}" color="#1F3A5F">LinkedIn</link>'
        )

    if contacts:
        content.append(
            Paragraph(
                " | ".join(contacts),
                styles["contact"]
            )
        )

    content.append(Spacer(1, 10))

    # ---------------- PROFESSIONAL SUMMARY ----------------

    summary = resume_data.get("summary")

    if summary:
        add_section(content, "Professional Summary", styles)

        content.append(
            Paragraph(
                safe_text(summary),
                styles["normal"]
            )
        )

    # ---------------- EDUCATION ----------------

    education = resume_data.get("education", {})

    if education:

        add_section(content, "Education", styles)

        content.append(
            Paragraph(
                f'<b>{safe_text(education.get("degree"))}</b>',
                styles["subheading"]
            )
        )

        for field in ["qualification", "college", "start_date", "end_date"]:

            value = education.get(field)

            if value:
                content.append(
                    Paragraph(
                        safe_text(value),
                        styles["normal"]
                    )
                )

    # ---------------- WORK EXPERIENCE ----------------

    experiences = resume_data.get("experience", [])

    if experiences:

        add_section(content, "Work Experience", styles)

        for exp in experiences:

            heading = (
                f'<b>{safe_text(exp.get("position"))}</b>'
                f' - {safe_text(exp.get("company"))}'
            )

            details = [
                Paragraph(heading, styles["subheading"])
            ]

            employment = exp.get("employment_type")

            if employment:
                details.append(
                    Paragraph(
                        safe_text(employment),
                        styles["normal"]
                    )
                )

            start = exp.get("start_date", "")
            end = (
                "Present"
                if exp.get("currently_working")
                else exp.get("end_date", "")
            )

            if start or end:
                details.append(
                    Paragraph(
                        f"{safe_text(start)} - {safe_text(end)}",
                        styles["normal"]
                    )
                )

            description = exp.get("description")

            if description:
                details.append(
                    Paragraph(
                        safe_text(description),
                        styles["normal"]
                    )
                )

            content.append(
                KeepTogether(details)
            )

            content.append(Spacer(1, 6))

    # ---------------- PROJECTS ----------------

    projects = resume_data.get("projects", [])

    if projects:

        add_section(content, "Projects", styles)

        for project in projects:

            details = [
                Paragraph(
                    f'<b>{safe_text(project.get("name"))}</b>',
                    styles["subheading"]
                )
            ]

            tech = project.get("technologies")

            if tech:
                details.append(
                    Paragraph(
                        f"Technologies: {safe_text(tech)}",
                        styles["normal"]
                    )
                )

            description = project.get("description")

            if description:
                details.append(
                    Paragraph(
                        safe_text(description),
                        styles["normal"]
                    )
                )

            url = project.get("url")

            if url and str(url).startswith(("https://", "http://")):

                safe_url = escape(
                    str(url),
                    {'"': '&quot;'}
                )

                details.append(
                    Paragraph(
                        f'<link href="{safe_url}" color="#1F3A5F">'
                        'View Project</link>',
                        styles["normal"]
                    )
                )

            content.append(KeepTogether(details))
            content.append(Spacer(1, 6))

    # ---------------- SKILLS ----------------

    technical = resume_data.get("technical_skills", [])
    soft = resume_data.get("soft_skills", [])
    additional = resume_data.get("additional_skills", "")

    if technical or soft or additional:

        add_section(content, "Skills", styles)

        if technical:
            content.append(
                Paragraph(
                    f'<b>Technical Skills:</b> '
                    f'{safe_text(", ".join(technical))}',
                    styles["normal"]
                )
            )

        if soft:
            content.append(
                Paragraph(
                    f'<b>Soft Skills:</b> '
                    f'{safe_text(", ".join(soft))}',
                    styles["normal"]
                )
            )

        if additional:
            content.append(
                Paragraph(
                    f'<b>Additional Skills:</b> '
                    f'{safe_text(additional)}',
                    styles["normal"]
                )
            )

    # ---------------- FOOTER ----------------

    def footer(canvas, doc):

        canvas.saveState()

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(GREY)

        canvas.drawCentredString(
            A4[0] / 2,
            10 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    # ---------------- BUILD PDF ----------------

    pdf.build(
        content,
        onFirstPage=footer,
        onLaterPages=footer
    )

    buffer.seek(0)

    return buffer.getvalue()
