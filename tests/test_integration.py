
import pytest
import json

from services.career_analyzer import CareerAnalyzer

from parsers.output_schemas import CareerAssessment

from utils.report_generator import (
    generate_pdf_report,
    generate_json_report
)

from utils.validator import (
    validate_roadmap,
    validate_interview_questions,
    calculate_readiness_score
)

from config.settings import (
    ROADMAP_WEEKS,
    TOTAL_INTERVIEW_QUESTIONS
)


# Fixture: Generate a real career assessment

@pytest.fixture(scope="module")
def career_assessment():

    student_profile = """
    Name: Rahul Sharma
    Education: B.Tech Computer Science
    Academic Year: Final Year
    CGPA: 8.2 out of 10

    Technical Skills:
    Python, SQL, Pandas, NumPy,
    Machine Learning and Matplotlib.

    Projects:
    Sentiment Analysis using Python,
    CountVectorizer and Naive Bayes.

    Internship:
    Two-month Data Analytics internship.
    Created reports using Python and SQL.

    Certifications:
    Completed Python and Machine Learning courses.

    Problem-solving Skills:
    Solved 50 Python programming problems.

    Communication:
    Presented academic projects to classmates.

    Resume and Portfolio:
    GitHub portfolio containing three projects.
    """

    target_role = "Data Analyst"

    analyzer = CareerAnalyzer()

    result = analyzer.analyze(
        student_profile=student_profile,
        target_role=target_role
    )

    return result


# Test 1: Correct output object

def test_assessment_output(career_assessment):

    assert isinstance(
        career_assessment,
        CareerAssessment
    )


# Test 2: Correct target role

def test_target_role(career_assessment):

    assert career_assessment.target_role == "Data Analyst"


# Test 3: Student summary generated

def test_student_summary(career_assessment):

    assert career_assessment.student_summary.strip()


# Test 4: Strengths generated

def test_strengths_generated(career_assessment):

    assert len(career_assessment.strengths) > 0


# Test 5: Technical skills generated

def test_technical_skills(career_assessment):

    assert len(career_assessment.technical_skills) > 0


# Test 6: Skill gaps generated

def test_skill_gaps(career_assessment):

    assert len(career_assessment.skill_gaps) > 0


# Test 7: Career recommendations

def test_recommended_roles(career_assessment):

    assert len(career_assessment.recommended_roles) == 3


# Test 8: Readiness score consistency

def test_readiness_score(career_assessment):

    expected_score = calculate_readiness_score(
        career_assessment.score_breakdown
    )

    assert career_assessment.readiness_score == expected_score

    if expected_score is not None:

        assert 0 <= expected_score <= 100


# Test 9: Learning roadmap

def test_learning_roadmap(career_assessment):

    assert len(
        career_assessment.learning_roadmap
    ) == ROADMAP_WEEKS

    validate_roadmap(
        career_assessment.learning_roadmap
    )


# Test 10: Interview questions

def test_interview_questions(career_assessment):

    assert len(
        career_assessment.interview_questions
    ) == TOTAL_INTERVIEW_QUESTIONS

    validate_interview_questions(
        career_assessment.interview_questions
    )


# Test 11: PDF report generation

def test_integration_pdf(career_assessment):

    pdf_data = generate_pdf_report(
        career_assessment
    )

    assert isinstance(pdf_data, bytes)

    assert pdf_data.startswith(b"%PDF")


# Test 12: JSON report generation

def test_integration_json(career_assessment):

    json_data = generate_json_report(
        career_assessment
    )

    result = json.loads(json_data)

    assert result == career_assessment.model_dump(
        mode="json"
    )
