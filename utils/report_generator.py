from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

from parsers.output_schemas import CareerAssessment


def generate_pdf_report(result: CareerAssessment) -> bytes:

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    styles["Title"].textColor = colors.HexColor("#1E3A5F")

    styles["Heading2"].textColor = colors.HexColor("#2563EB")

    story = []


    # Helper function for adding text

    def add_text(text, style="Normal"):

        story.append(
            Paragraph(
                escape(str(text)),
                styles[style]
            )
        )

        story.append(Spacer(1, 8))


    # Report title

    add_text(
        "Student Career Assessment Report",
        "Title"
    )

    add_text(
        f"Generated on: {datetime.now():%d-%m-%Y}"
    )

    add_text(
        f"Target Job Role: {result.target_role}"
    )


    # Student summary

    add_text("1. Student Summary", "Heading2")

    add_text(result.student_summary)


    # Readiness score

    add_text("2. Placement Readiness", "Heading2")

    if result.readiness_score is not None:

        add_text(
            f"Overall Score: {result.readiness_score}/100"
        )

    else:

        add_text(
            "Overall Score: Insufficient Evidence"
        )

    add_text(result.score_explanation)


    # Score breakdown

    add_text("Score Breakdown", "Heading3")

    for item in result.score_breakdown:

        score = (
            f"{item.score}/100"
            if item.score is not None
            else "Insufficient Evidence"
        )

        add_text(
            f"{item.category} - {score}",
            "Heading4"
        )

        add_text(f"Weight: {item.weight}%")

        add_text(f"Evidence: {item.evidence}")


    # Student strengths

    add_text("3. Student Strengths", "Heading2")

    for item in result.strengths:

        add_text(item.skill, "Heading3")

        add_text(item.description)

        add_text(f"Evidence: {item.evidence}")


    # Technical skill analysis

    add_text("4. Technical Skill Analysis", "Heading2")

    for item in result.technical_skills:

        skill_data = item.model_dump()

        add_text(item.skill_name, "Heading3")

        for key, value in skill_data.items():

            if key != "skill_name":

                label = key.replace("_", " ").title()

                add_text(f"{label}: {value}")


    # Skill gaps

    add_text("5. Skill Gap Analysis", "Heading2")

    for item in result.skill_gaps:

        add_text(item.skill_name, "Heading3")

        add_text(f"Priority: {item.role_importance}")

        add_text(
            f"Current Evidence: {item.current_evidence}"
        )

        add_text(
            f"Recommendation: {item.recommendation}"
        )


    # Recommended career roles

    add_text("6. Career Recommendations", "Heading2")

    for item in result.recommended_roles:

        add_text(item.job_title, "Heading3")

        add_text(item.reason)

        add_text(
            "Existing Skills: " +
            ", ".join(item.existing_skills)
        )

        add_text(
            "Missing Skills: " +
            ", ".join(item.missing_skills)
        )

        add_text(f"Preparation: {item.preparation}")


    # Learning roadmap

    add_text("7. Learning Roadmap", "Heading2")

    for item in result.learning_roadmap:

        add_text(
            f"Week {item.week}: {item.skill_to_learn}",
            "Heading3"
        )

        add_text(f"Priority: {item.priority}")

        add_text(f"Duration: {item.duration}")

        add_text(f"Importance: {item.why_important}")

        add_text(f"Activity: {item.learning_activity}")

        add_text(
            f"Expected Outcome: {item.expected_outcome}"
        )


    # Interview preparation

    add_text("8. Interview Preparation", "Heading2")

    for index, item in enumerate(
        result.interview_questions, start=1
    ):

        add_text(
            f"Q{index}. {item.question}",
            "Heading3"
        )

        add_text(f"Category: {item.category}")

        add_text("Expected Answer Points:")

        for point in item.expected_answer_points:

            add_text(f"- {point}")


    # Assessment limitations

    add_text("9. Assessment Limitations", "Heading2")

    for item in result.limitations:

        add_text(f"- {item}")


    # Disclaimer

    add_text("Disclaimer", "Heading2")

    add_text(
        "This report is AI-generated based on student "
        "information. It is intended for career guidance "
        "and does not guarantee employment or placement."
    )


    # Build PDF

    doc.build(story)

    pdf_data = buffer.getvalue()

    buffer.close()

    return pdf_data


def generate_json_report(result: CareerAssessment) -> str:

    return result.model_dump_json(indent=4)