
import pytest
import json

from io import BytesIO
from pypdf import PdfReader

from parsers.output_schemas import (
    CareerAssessment,
    Strength
)

from utils.report_generator import (
    generate_pdf_report,
    generate_json_report
)


# Fixture: Sample career assessment

@pytest.fixture
def sample_assessment():

    return CareerAssessment(

        student_summary=(
            "Rahul is a final-year B.Tech student "
            "with Python and SQL skills."
        ),

        target_role="Data Analyst",

        strengths=[
            Strength(
                skill="Python",
                description="Good programming knowledge",
                evidence="Completed Python project"
            )
        ],

        technical_skills=[],

        skill_gaps=[],

        recommended_roles=[],

        readiness_score=None,

        score_explanation="Insufficient evidence",

        score_breakdown=[],

        learning_roadmap=[],

        interview_questions=[],

        limitations=[
            "Limited student information"
        ]
    )


# Test 1: PDF data type

def test_pdf_data_type(sample_assessment):

    pdf_data = generate_pdf_report(
        sample_assessment
    )

    assert isinstance(pdf_data, bytes)


# Test 2: PDF is not empty

def test_pdf_not_empty(sample_assessment):

    pdf_data = generate_pdf_report(
        sample_assessment
    )

    assert len(pdf_data) > 0


# Test 3: Valid PDF signature

def test_pdf_signature(sample_assessment):

    pdf_data = generate_pdf_report(
        sample_assessment
    )

    assert pdf_data.startswith(b"%PDF")


# Test 4: PDF readability and content

def test_pdf_readability(sample_assessment):

    pdf_data = generate_pdf_report(
        sample_assessment
    )

    reader = PdfReader(
        BytesIO(pdf_data)
    )

    assert len(reader.pages) > 0

    text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    assert "Student Career Assessment Report" in text

    assert "Data Analyst" in text

    assert "Python" in text


# Test 5: JSON data type

def test_json_data_type(sample_assessment):

    json_data = generate_json_report(
        sample_assessment
    )

    assert isinstance(json_data, str)


# Test 6: Valid JSON format

def test_json_validity(sample_assessment):

    json_data = generate_json_report(
        sample_assessment
    )

    result = json.loads(json_data)

    assert isinstance(result, dict)


# Test 7: Correct JSON content

def test_json_content(sample_assessment):

    json_data = generate_json_report(
        sample_assessment
    )

    result = json.loads(json_data)

    assert result["target_role"] == "Data Analyst"

    assert result["readiness_score"] is None

    assert result["strengths"][0]["skill"] == "Python"

    assert result == sample_assessment.model_dump(
        mode="json"
    )


# Test 8: Reconstruct Pydantic object

def test_json_reconstruction(sample_assessment):

    json_data = generate_json_report(
        sample_assessment
    )

    reconstructed = CareerAssessment.model_validate_json(
        json_data
    )

    assert reconstructed == sample_assessment
