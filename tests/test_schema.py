
import pytest
from pydantic import ValidationError

from parsers.output_schemas import (
    Strength,
    ScoreCategory,
    SkillGap,
    RoadmapItem,
    InterviewQuestion,
    LearningRoadmapAssessment
)


# Test 1: Valid strength

def test_valid_strength():

    strength = Strength(
        skill="Python",
        description="Good programming knowledge",
        evidence="Completed Python project"
    )

    assert strength.skill == "Python"


# Test 2: Missing mandatory field

def test_missing_strength_field():

    with pytest.raises(ValidationError):

        Strength(
            skill="Python",
            description="Good programming knowledge"
        )


# Test 3: Valid score

def test_valid_score():

    category = ScoreCategory(
        category="Technical Skills",
        weight=30,
        score=80,
        evidence="Python project completed",
        status="Assessed"
    )

    assert category.score == 80


# Test 4: Score above 100

def test_score_above_100():

    with pytest.raises(ValidationError):

        ScoreCategory(
            category="Technical Skills",
            weight=30,
            score=120,
            evidence="Sample evidence",
            status="Assessed"
        )


# Test 5: Negative score

def test_negative_score():

    with pytest.raises(ValidationError):

        ScoreCategory(
            category="Technical Skills",
            weight=30,
            score=-10,
            evidence="Sample evidence",
            status="Assessed"
        )


# Test 6: Invalid weight

def test_invalid_weight():

    with pytest.raises(ValidationError):

        ScoreCategory(
            category="Technical Skills",
            weight=110,
            score=80,
            evidence="Sample evidence",
            status="Assessed"
        )


# Test 7: Invalid assessment status

def test_invalid_status():

    with pytest.raises(ValidationError):

        ScoreCategory(
            category="Technical Skills",
            weight=30,
            score=80,
            evidence="Sample evidence",
            status="Unknown"
        )


# Test 8: Null score is allowed

def test_optional_score():

    category = ScoreCategory(
        category="Technical Skills",
        weight=30,
        score=None,
        evidence="No evidence available",
        status="Insufficient Evidence"
    )

    assert category.score is None


# Test 9: Invalid skill gap priority

def test_invalid_skill_gap_priority():

    with pytest.raises(ValidationError):

        SkillGap(
            skill_name="SQL",
            current_evidence="Basic knowledge",
            role_importance="Very High",
            recommendation="Practice SQL queries"
        )


# Test 10: Invalid roadmap week

def test_invalid_roadmap_week():

    with pytest.raises(ValidationError):

        RoadmapItem(
            week=0,
            skill_to_learn="SQL",
            why_important="Required for target role",
            learning_activity="Practice SQL queries",
            expected_outcome="Improved SQL skills",
            priority="High",
            duration="5 hours"
        )


# Test 11: Invalid interview category

def test_invalid_interview_category():

    with pytest.raises(ValidationError):

        InterviewQuestion(
            question="What is Python?",
            category="General",
            expected_answer_points=[
                "Programming language"
            ]
        )


# Test 12: Invalid roadmap length

def test_invalid_roadmap_length():

    with pytest.raises(ValidationError):

        LearningRoadmapAssessment(
            learning_roadmap=[]
        )
