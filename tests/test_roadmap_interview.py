import pytest

from utils.validator import (
    validate_roadmap,
    validate_interview_questions
)

from parsers.output_schemas import (
    RoadmapItem,
    InterviewQuestion
)

from config.settings import (
    ROADMAP_WEEKS,
    INTERVIEW_DISTRIBUTION
)

@pytest.fixture
def sample_roadmap():

    return [
        RoadmapItem(
            week=week,
            skill_to_learn=f"Skill {week}",
            why_important="Required for target role",
            learning_activity="Practice exercises",
            expected_outcome="Improved technical skills",
            priority="High",
            duration="5 hours"
        )

        for week in range(1, ROADMAP_WEEKS + 1)
    ]

@pytest.fixture
def sample_interview_questions():

    questions = []

    for category, count in INTERVIEW_DISTRIBUTION.items():

        for i in range(1, count + 1):

            questions.append(
                InterviewQuestion(
                    question=f"{category} Question {i}",
                    category=category,
                    expected_answer_points=[
                        "Sample answer point"
                    ]
                )
            )

    return questions


def test_valid_roadmap(sample_roadmap):

    validate_roadmap(sample_roadmap)

def test_short_roadmap(sample_roadmap):

    sample_roadmap.pop()

    with pytest.raises(ValueError):

        validate_roadmap(sample_roadmap)

def test_extra_roadmap_weeks(sample_roadmap):

    extra_week = sample_roadmap[-1].model_copy(
        update={"week": 9}
    )

    sample_roadmap.append(extra_week)

    with pytest.raises(ValueError):

        validate_roadmap(sample_roadmap)


def test_duplicate_roadmap_weeks(sample_roadmap):

    sample_roadmap[-1].week = 1

    with pytest.raises(ValueError):

        validate_roadmap(sample_roadmap)

def test_invalid_week_numbers(sample_roadmap):

    sample_roadmap[-1].week = 10

    with pytest.raises(ValueError):

        validate_roadmap(sample_roadmap)

def test_valid_interview_questions(
    sample_interview_questions
):

    validate_interview_questions(
        sample_interview_questions
    )

def test_missing_interview_questions(
    sample_interview_questions
):

    sample_interview_questions.pop()

    with pytest.raises(ValueError):

        validate_interview_questions(
            sample_interview_questions
        )

def test_invalid_interview_distribution(
    sample_interview_questions
):

    sample_interview_questions[0].category = "HR"

    with pytest.raises(ValueError):

        validate_interview_questions(
            sample_interview_questions
        )

def test_duplicate_interview_questions(
    sample_interview_questions
):

    sample_interview_questions[1].question = (
        sample_interview_questions[0].question
    )

    with pytest.raises(ValueError):

        validate_interview_questions(
            sample_interview_questions
        )


    

