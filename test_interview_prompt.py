from models.llm_config import llm

from prompts.skill_prompt import skill_prompt
from prompts.interview_prompt import interview_prompt

from parsers.output_schemas import (
    SkillAssessment,
    InterviewAssessment
)

student_profile = """
Name: Rahul
Education: B.Tech Computer Science
Year: Final Year
CGPA: 7.8
Skills: Python, SQL, Pandas, Machine Learning
Project: Sentiment Analysis using Machine Learning
Internship: No internship experience
"""

target_role = "Data Analyst"


# Step 1: Create skill analysis chain

skill_chain = (
    skill_prompt |
    llm.with_structured_output(SkillAssessment)
)

skill_response = skill_chain.invoke({
    "student_profile": student_profile,
    "target_role": target_role
})


# Step 2: Extract skill gaps

skill_gaps = skill_response.model_dump_json(
    include={"skill_gaps"},
    indent=4
)


# Step 3: Create interview chain

interview_chain = (
    interview_prompt |
    llm.with_structured_output(InterviewAssessment)
)


# Step 4: Generate interview questions

interview_response = interview_chain.invoke({
    "student_profile": student_profile,
    "target_role": target_role,
    "skill_gaps": skill_gaps
})


# Step 5: Display structured output

# print(interview_response.model_dump_json(indent=4))

for index, item in enumerate(
    interview_response.interview_questions,
    start=1
):

    print(f"\nQuestion {index}: {item.question}")

    print("Category:", item.category)

    print("Expected Answer Points:")

    for point in item.expected_answer_points:
        print("-", point)

    print("-" * 60)