import pytest

from utils.validator import (
    validate_student_input,
    calculate_readiness_score
)

from parsers.output_schemas import ScoreCategory
from config.settings import READINESS_WEIGHTS


# Test 1: Valid student profile

def test_valid_student_profile():

    student_profile = """
    Rahul is a final-year B.Tech student
    with Python, SQL and Machine Learning skills.
    """

    validate_student_input(
        student_profile,
        "Data Analyst"
    )


# Test 2: Empty student profile

def test_empty_student_profile():

    with pytest.raises(ValueError):

        validate_student_input(
            "",
            "Data Analyst"
        )


# Test 3: Short student profile

def test_short_student_profile():

    with pytest.raises(ValueError):

        validate_student_input(
            "Python student",
            "Data Analyst"
        )


# Test 4: Empty target role

def test_empty_target_role():

    student_profile = """
    Rahul is a final-year B.Tech student
    with Python, SQL and Machine Learning skills.
    """

    with pytest.raises(ValueError):

        validate_student_input(
            student_profile,
            ""
        )


# Test 5: Readiness score calculation

def test_readiness_score():

    scores = [80, 70, 60, 50, 60]

    score_breakdown = []

    for (category, weight), score in zip(
        READINESS_WEIGHTS.items(),
        scores
    ):

        score_breakdown.append(
            ScoreCategory(
                category=category,
                weight=weight,
                score=score,
                evidence="Sample test evidence",
                status="Assessed"
            )
        )

    result = calculate_readiness_score(
        score_breakdown
    )

    assert result == 67.0


# Test 6: Insufficient evidence

def test_insufficient_evidence():

    score_breakdown = []

    for category, weight in READINESS_WEIGHTS.items():

        score_breakdown.append(
            ScoreCategory(
                category=category,
                weight=weight,
                score=None,
                evidence="No evidence provided",
                status="Insufficient Evidence"
            )
        )

    result = calculate_readiness_score(
        score_breakdown
    )

    assert result is None


# Test 7: Missing score categories

def test_missing_score_categories():

    with pytest.raises(ValueError):

        calculate_readiness_score([])