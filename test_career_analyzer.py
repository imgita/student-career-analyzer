from services.career_analyzer import CareerAnalyzer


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

target_role = "Data Analyst"


try:

    analyzer = CareerAnalyzer()

    print("Analyzing student profile...")
    print("Please wait...\n")

    response = analyzer.analyze(
        student_profile=student_profile,
        target_role=target_role
    )

    print(response.model_dump_json(indent=4))

    print("\nCareer analysis completed successfully!")

except Exception as e:

    print("Error:", e)