# Application settings

APP_NAME = "Student Career Analyzer"

APP_VERSION = "1.0.0"


# Placement readiness weights

READINESS_WEIGHTS = {
    "Technical Skills": 30,
    "Project Experience": 25,
    "Problem-solving Skills": 15,
    "Communication and Interview Preparation": 15,
    "Resume and Portfolio Evidence": 15
}


# Learning roadmap settings

ROADMAP_WEEKS = 8


# Interview settings

INTERVIEW_DISTRIBUTION = {
    "Technical": 4,
    "Programming": 3,
    "Project": 3,
    "HR": 2
}

TOTAL_INTERVIEW_QUESTIONS = sum(
    INTERVIEW_DISTRIBUTION.values()
)


# Input validation settings

MIN_PROFILE_LENGTH = 50

MAX_PROFILE_LENGTH = 10000

# LLM retry configuration

MAX_LLM_ATTEMPTS = 3

LLM_RETRY_DELAY = 1

LLM_TIMEOUT = 60