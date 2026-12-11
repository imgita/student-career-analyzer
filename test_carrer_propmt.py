from models.llm_config import llm
from prompts.career_prompt import career_prompt
from parsers.output_schemas import CareerRecommendationAssessment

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

structured_llm = llm.with_structured_output(
    CareerRecommendationAssessment
)

chain = career_prompt | structured_llm

response = chain.invoke({
    "student_profile": student_profile,
    "target_role": target_role
})

print(response.model_dump_json(indent=4))