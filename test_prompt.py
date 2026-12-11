# from models.llm_config import llm
# from prompts.profile_prompt import profile_prompt

# student_profile = """
# Name: Rahul
# Education: B.Tech Computer Science
# Year: Final Year
# CGPA: 7.8
# Skills: Python, SQL, Pandas, Machine Learning
# Project: Sentiment Analysis using Machine Learning
# Internship: No internship experience
# Career Interest: Data Analyst
# """

# chain = profile_prompt | llm

# response = chain.invoke({
#     "student_profile": student_profile
# })

# print(response.content)



from models.llm_config import llm
from prompts.profile_prompt import profile_prompt
from parsers.output_schemas import ProfileAssessment

student_profile = """
Name: Rahul
Education: B.Tech Computer Science
Year: Final Year
CGPA: 7.8
Skills: Python, SQL, Pandas, Machine Learning
Project: Sentiment Analysis using Machine Learning
Internship: No internship experience
Career Interest: Data Analyst
"""

structured_llm = llm.with_structured_output(ProfileAssessment)

chain = profile_prompt | structured_llm

response = chain.invoke({
    "student_profile": student_profile
})

# print(response.student_summary)

# print(response.strengths[0].skill)

# print(response.limitations)

print(type(response))