from parsers.output_schemas import Strength

student_strength = Strength(
    skill="python",
    description="Python is a versatile programming language that is widely used in various domains such as web development, data analysis, artificial intelligence, and more. It has a simple syntax that makes it easy to learn and use.",
    evidence="The student has completed multiple projects using Python, including a web application and a data"
)

print(student_strength.model_dump())