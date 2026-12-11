
from models.llm_config import llm

try:

    response = llm.invoke(
        "Explain what Python is in three sentences."
    )

    print("Groq connection successful!")

    print("\nLLM Response:")
    print(response.content)

except Exception as e:

    print("Something went wrong!")

    print("Error:", e)
