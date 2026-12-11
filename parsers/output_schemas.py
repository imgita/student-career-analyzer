from pydantic import BaseModel,Field
from typing import List, Optional,Literal

class Strength(BaseModel):

    skill: str = Field(
        description="Student's key strength"
    )

    description: str = Field(
        description="Explanation of the strength"
    )

    evidence: str = Field(
        description="Evidence supporting the strength"
    )

class SkillAnalysis(BaseModel):
    
    skill_name: str = Field(
        description="Technical skill name"
    )

    proficiency_level: Literal[
        "Beginner", "Intermediate", "Advanced", "Expert"
    ] = Field(
        description="Proficiency level of the skill"
    )

    evidence: str = Field(
        description="Evidence supporting the proficiency level"
    )


class SkillGap(BaseModel):

    skill_name: str = Field(
        description="Missing or insufficient skill"
    )

    current_evidence: str = Field(
        description="Evidence of the student's current knowledge"
    )

    role_importance: Literal[
        "High", "Medium", "Low"
    ] = Field(
        description="Importance of the skill for the target role"
    )

    recommendation: str = Field(
        description="Recommendation to improve the skill"
    )

class RecommendedRole(BaseModel):

    job_title: str = Field(
        description="Recommended job role"
    )

    reason: str = Field(
        description="Reason for recommending this role"
    )

    existing_skills: List[str] = Field(
        description="Student's existing relevant skills"
    )

    missing_skills: List[str] = Field(
        description="Skills required for this role"
    )

    preparation: str = Field(
        description="Suggested preparation for this role"
    )

class ScoreCategory(BaseModel):

    category: str = Field(
        description="Placement readiness assessment category"
    )

    weight: float = Field(
        ge=0,
        le=100,
        description="Percentage weight of the category"
    )

    score: Optional[float] = Field(
        default=None,
        ge=0,
        le=100,
        description="Student's score in this category"
    )

    evidence: str = Field(
        description="Evidence supporting the assigned score"
    )

    status: Literal[
        "Assessed",
        "Insufficient Evidence"
    ] = Field(
        description="Assessment status of the category"
    )

class RoadmapItem(BaseModel):

    week: int = Field(
        ge=1,
        description="Week number in the learning roadmap"
    )

    skill_to_learn: str = Field(
        description="Skill the student should learn"
    )

    why_important: str = Field(
        description="Importance of this skill for the target role"
    )

    learning_activity: str = Field(
        description="Recommended learning activity"
    )

    expected_outcome: str = Field(
        description="Expected outcome after completing the activity"
    )

    priority: Literal[
        "High", "Medium", "Low"
    ] = Field(
        description="Priority of learning this skill"
    )

    duration: str = Field(
        description="Estimated time required"
    )

class InterviewQuestion(BaseModel):

    question: str = Field(
        description="Interview question for the student"
    )

    category: Literal[
        "Technical",
        "Programming",
        "Project",
        "HR"
    ] = Field(
        description="Category of interview question"
    )

    expected_answer_points: List[str] = Field(
        description="Key points expected in the answer"
    )


class CareerAssessment(BaseModel):

    student_summary: str = Field(
        description="Overall summary of the student's profile"
    )

    target_role: str = Field(
        description="Student's target career role"
    )

    strengths: List[Strength] = Field(
        description="List of student strengths"
    )

    technical_skills: List[SkillAnalysis] = Field(
        description="Detailed technical skill analysis"
    )

    skill_gaps: List[SkillGap] = Field(
        description="Identified skill gaps"
    )

    recommended_roles: List[RecommendedRole] = Field(
        description="Suitable career role recommendations"
    )

    readiness_score: Optional[float] = Field(
        default=None,
        ge=0,
        le=100,
        description="Overall placement readiness score"
    )

    score_explanation: str = Field(
        description="Explanation of the placement readiness score"
    )

    score_breakdown: List[ScoreCategory] = Field(
        description="Category-wise readiness assessment"
    )

    learning_roadmap: List[RoadmapItem] = Field(
        description="Personalized learning roadmap"
    )

    interview_questions: List[InterviewQuestion] = Field(
        description="Recommended interview preparation questions"
    )

    limitations: List[str] = Field(
        description="Limitations and insufficient information"
    )

class ProfileAssessment(BaseModel):

    student_summary: str = Field(
        description="Professional summary of the student profile"
    )

    strengths: List[Strength] = Field(
        description="Student strengths supported by provided evidence"
    )

    limitations: List[str] = Field(
        description="Missing or insufficient student information"
    )

class SkillAssessment(BaseModel):

    technical_skills: List[SkillAnalysis] = Field(
        description="Detailed analysis of existing technical skills"
    )

    skill_gaps: List[SkillGap] = Field(
        description="Skill gaps based on the target job role"
    )

class CareerRecommendationAssessment(BaseModel):

    recommended_roles: List[RecommendedRole] = Field(
        description="Suitable job roles for the student"
    )

    score_breakdown: List[ScoreCategory] = Field(
        description="Category-wise placement readiness assessment"
    )

    score_explanation: str = Field(
        description="Explanation of the student's placement readiness"
    )

class LearningRoadmapAssessment(BaseModel):

    learning_roadmap: List[RoadmapItem] = Field(
        min_length=8,
        max_length=8,
        description=(
            "Exactly 8 roadmap items. "
            "One item per week from week 1 to week 8. "
            "No duplicate weeks."
        )
    )

class InterviewAssessment(BaseModel):

    interview_questions: List[InterviewQuestion] = Field(
        description="Personalized interview preparation questions"
    )




