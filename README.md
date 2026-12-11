
# Student Career Analyzer

An AI-powered career guidance and placement preparation
application that analyzes student profiles and generates
personalized career recommendations, skill gap assessments,
learning roadmaps, and interview preparation questions.

## Project Objective

To help students understand their existing skills,
identify career opportunities, recognize skill gaps,
and prepare for their target job roles using Generative AI.

## Key Features

- Student profile analysis
- Identification of student strengths
- Technical skill assessment
- Skill gap analysis
- Personalized career recommendations
- Weighted placement readiness assessment
- Personalized 8-week learning roadmap
- 12 role-specific interview questions
- Interactive Streamlit dashboard
- PDF report generation
- JSON report generation
- Pydantic structured output validation
- Automated unit and integration testing

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.10 | Programming language |
| Groq | LLM inference |
| LangChain | LLM orchestration |
| LCEL | Chain composition |
| Pydantic | Structured output validation |
| Streamlit | User interface |
| ReportLab | PDF generation |
| Pytest | Automated testing |
| Python-dotenv | Environment configuration |
| Logging | Logging utility |

## Application Architecture

Student Profile Input
        |
        v
Streamlit Interface
        |
        v
Career Analyzer Service
        |
        v
LangChain + Groq LLM
        |
        v
Pydantic Structured Output
        |
        v
Business Rule Validation
        |
        v
Career Assessment
        |
        v
Interactive Dashboard
        |
        v
PDF and JSON Reports

## Project Structure

    student-career-analyzer/
    |
    |-- config/
    |   |-- settings.py
    |
    |-- models/
    |   |-- llm_config.py
    |
    |-- parsers/
    |   |-- output_schemas.py
    |
    |-- prompts/
    |   |-- profile_prompt.py
    |   |-- skill_prompt.py
    |   |-- career_prompt.py
    |   |-- roadmap_prompt.py
    |   |-- interview_prompt.py
    |
    |-- services/
    |   |-- career_analyzer.py
    |
    |-- utils/
    |   |-- validator.py
    |   |-- report_generator.py
    |   |-- exceptions.py
    |   |-- logger.py
    |   |-- llm_handler.py
    |
    |-- ui/
    |   |-- profile_input.py
    |   |-- results_dashboard.py
    |
    |-- tests/
    |-- app.py
    |-- requirements.txt
    |-- requirements-dev.txt
    |-- .gitignore
    |-- README.md

## Placement Readiness Assessment

The application calculates placement readiness using
a weighted assessment approach.

| Assessment Category | Weight |
|---------------------|--------|
| Technical Skills | 30% |
| Project Experience | 25% |
| Problem-solving Skills | 15% |
| Communication and Interview Preparation | 15% |
| Resume and Portfolio Evidence | 15% |
| Total | 100% |

If sufficient evidence is unavailable, the application
does not generate an overall readiness score.

## Installation and Setup

### 1. Clone the repository

    git clone https://github.com/YOUR_USERNAME/student-career-analyzer.git

    cd student-career-analyzer

### 2. Create a virtual environment

    python -m venv .venv

### 3. Activate the virtual environment

Windows:

    .venv\Scripts\activate

Linux or macOS:

    source .venv/bin/activate

### 4. Install dependencies

    pip install -r requirements.txt

### 5. Configure environment variables

Create a .env file in the project root directory.

    GROQ_API_KEY=your_groq_api_key
    GROQ_MODEL=your_supported_groq_model

Never commit the .env file to GitHub.

### 6. Run the application

    streamlit run app.py

## Application Workflow

1. Enter student academic and technical information.
2. Select the target career role.
3. Submit the student profile for analysis.
4. Review strengths and technical skills.
5. Identify skill gaps and career recommendations.
6. Review the placement readiness assessment.
7. Follow the personalized 8-week learning roadmap.
8. Prepare using generated interview questions.
9. Download the assessment in PDF or JSON format.

## Automated Testing

The project includes 76 automated test cases
that have passed during local development.

| Testing Module | Passed Tests |
|----------------|--------------|
| Input and score validation | 7 |
| Roadmap and interview validation | 9 |
| Pydantic schema validation | 12 |
| PDF and JSON report generation | 8 |
| Backend integration testing | 12 |
| Custom exception testing | 13 |
| Logger testing | 7 |
| LLM retry handler testing | 8 |
| Total | 76 |

Install development dependencies:

    pip install -r requirements-dev.txt

Run offline tests:

    python -m pytest tests/ --ignore=tests/test_integration.py -v

Run all tests:

    python -m pytest tests/ -v

Integration tests require an active Groq API key
and internet connectivity.

## Software Engineering Principles

- Modular architecture
- Separation of concerns
- Reusable prompt templates
- Structured LLM output
- Input and output validation
- Configuration management
- Automated testing
- Custom exception hierarchy
- Mock-based testing

## Limitations

- AI recommendations depend on student-provided information.
- Placement readiness scores are estimates.
- Generated recommendations may require human verification.
- Internet connectivity and Groq API access are required.
- Logging, custom exceptions and retry utilities have been
  independently tested but full application integration
  remains a future enhancement.

## Future Enhancements

- Resume upload and PDF extraction
- Resume and job description matching
- Retrieval-Augmented Generation (RAG)
- Real-time job market analysis
- Student progress tracking
- Database integration
- User authentication
- Full application-level retry and logging integration

## Privacy and Disclaimer

Student information is processed using an external
LLM service. Avoid submitting confidential or sensitive
personal information.

This application is designed for educational and career
guidance purposes. AI-generated assessments do not
guarantee employment or placement.

## Author

Geeta

Generative AI | Machine Learning | Python | Data Science



