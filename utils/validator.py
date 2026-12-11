from typing import List, Optional
from collections import Counter

from config.settings import (
    READINESS_WEIGHTS,
    ROADMAP_WEEKS,
    INTERVIEW_DISTRIBUTION,
    MIN_PROFILE_LENGTH,
    MAX_PROFILE_LENGTH
)

from parsers.output_schemas import (
    ScoreCategory,
    RoadmapItem,
    InterviewQuestion
)

def validate_student_input(
    student_profile: str,
    target_role: str
) -> None:

    if not student_profile.strip():
        raise ValueError(
            "Student profile cannot be empty."
        )

    if len(student_profile.strip()) < MIN_PROFILE_LENGTH:
        raise ValueError(
            "Please provide more student information."
        )

    if len(student_profile.strip()) > MAX_PROFILE_LENGTH:
        raise ValueError(
            "Student profile exceeds maximum length."
        )

    if not target_role.strip():
        raise ValueError(
            "Target job role cannot be empty."
        )

def calculate_readiness_score(
    score_breakdown: List[ScoreCategory]
) -> Optional[float]:

    expected_categories = set(
        READINESS_WEIGHTS.keys()
    )

    actual_categories = [
        item.category for item in score_breakdown
    ]

    # Validate category names and duplicates

    if (
        set(actual_categories) != expected_categories
        or len(actual_categories) != len(expected_categories)
    ):
        raise ValueError(
            "Invalid, duplicate or missing assessment categories."
        )

    weighted_score = 0.0
    insufficient_evidence = False

    for item in score_breakdown:

        expected_weight = READINESS_WEIGHTS[
            item.category
        ]

        # Validate category weight

        if item.weight != expected_weight:
            raise ValueError(
                f"Incorrect weight for {item.category}"
            )

        # Handle insufficient evidence

        if item.status == "Insufficient Evidence":

            if item.score is not None:
                raise ValueError(
                    f"Inconsistent score for {item.category}"
                )

            insufficient_evidence = True
            continue

        if item.score is None:
            raise ValueError(
                f"Missing score for {item.category}"
            )

        # Calculate weighted contribution

        weighted_score += (
            item.score * expected_weight / 100
        )

    if insufficient_evidence:
        return None

    return round(weighted_score, 2)

def validate_roadmap(
    roadmap: List[RoadmapItem]
) -> None:

    expected_weeks = set(
        range(1, ROADMAP_WEEKS + 1)
    )

    actual_weeks = [
        item.week for item in roadmap
    ]

    if len(roadmap) != ROADMAP_WEEKS:
        raise ValueError(
            f"Roadmap must contain {ROADMAP_WEEKS} weeks."
        )

    if set(actual_weeks) != expected_weeks:
        raise ValueError(
            "Roadmap contains invalid or duplicate weeks."
        )

def validate_interview_questions(
    questions: List[InterviewQuestion]
) -> None:

    actual_distribution = Counter(
        item.category for item in questions
    )

    if dict(actual_distribution) != INTERVIEW_DISTRIBUTION:

        raise ValueError(
            "Incorrect interview question distribution."
        )

    question_texts = [
        item.question.strip().lower()
        for item in questions
    ]

    if len(question_texts) != len(set(question_texts)):
        raise ValueError(
            "Duplicate interview questions found."
        )

