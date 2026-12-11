from utils.validator import (
    validate_student_input,
    calculate_readiness_score
)

from parsers.output_schemas import ScoreCategory
from config.settings import READINESS_WEIGHTS


# Test student input validation

student_profile = """
Rahul is a final-year B.Tech Computer Science
student with Python, SQL and Machine Learning skills.
"""

validate_student_input(
    student_profile,
    "Data Analyst"
)

print("Input validation successful!")


# Test readiness score calculation

scores = [80, 70, 60, 50, 60]

score_breakdown = []

for (category, weight), score in zip(
    READINESS_WEIGHTS.items(),
    scores
):

    item = ScoreCategory(
        category=category,
        weight=weight,
        score=score,
        evidence="Sample evidence for testing",
        status="Assessed"
    )

    score_breakdown.append(item)


result = calculate_readiness_score(
    score_breakdown
)

print("Placement Readiness Score:", result)