from groq import BadRequestError
from models.llm_config import llm

# Import prompt templates

from prompts.profile_prompt import profile_prompt
from prompts.skill_prompt import skill_prompt
from prompts.career_prompt import career_prompt
from prompts.roadmap_prompt import roadmap_prompt
from prompts.interview_prompt import interview_prompt


# Import Pydantic schemas

from parsers.output_schemas import (
    ProfileAssessment,
    SkillAssessment,
    CareerRecommendationAssessment,
    LearningRoadmapAssessment,
    InterviewAssessment,
    CareerAssessment
)


# Import validation functions

from utils.validator import (
    validate_student_input,
    calculate_readiness_score,
    validate_roadmap,
    validate_interview_questions
)

class CareerAnalyzer:

    def __init__(self):

        self.profile_chain = (
            profile_prompt |
            llm.with_structured_output(ProfileAssessment)
        )

        self.skill_chain = (
            skill_prompt |
            llm.with_structured_output(SkillAssessment)
        )

        self.career_chain = (
            career_prompt |
            llm.with_structured_output(
                CareerRecommendationAssessment
            )
        )

        self.roadmap_chain = (
            roadmap_prompt |
            llm.with_structured_output(
                LearningRoadmapAssessment
            )
        )

        self.interview_chain = (
            interview_prompt |
            llm.with_structured_output(
                InterviewAssessment
            )
        )

    def analyze(
            self,
            student_profile: str,
            target_role: str
    ) -> CareerAssessment:
    
            # Step 1: Validate student input
    
                validate_student_input(
                student_profile,
                target_role
                )
    
    
                # Step 2: Profile analysis
    
                profile_response = self.profile_chain.invoke({
                "student_profile": student_profile
                })
    
    
            # Step 3: Technical skill analysis
    
                skill_response = self.skill_chain.invoke({
                "student_profile": student_profile,
                "target_role": target_role
                })
    
    
            # Step 4: Extract skill gaps
    
                skill_gaps = skill_response.model_dump_json(
                    include={"skill_gaps"},
                    indent=4
                )
    
    
            # Step 5: Career recommendations
    
                career_response = self.career_chain.invoke({
                    "student_profile": student_profile,
                    "target_role": target_role
                })
    
    
            # Step 6: Calculate readiness score
    
                readiness_score = calculate_readiness_score(
                    career_response.score_breakdown
                )
    
    
                # Step 7 and 8: Generate and validate roadmap

                max_attempts = 3

                for attempt in range(max_attempts):

                    try:
                        print(
                              f"Generating roadmap:"
                              f"Attempting {attempt + 1} of {max_attempts}..."
                        ) 
                        roadmap_response = self.roadmap_chain.invoke({
                            "student_profile": student_profile,
                            "target_role": target_role,
                            "skill_gaps": skill_gaps
                        })          
                                           

                        validate_roadmap(
                            roadmap_response.learning_roadmap
                        )

                        print("Roadmap validation successful!")

                        break

                    except (ValueError, BadRequestError) as e:

                        if isinstance(e, BadRequestError):
                            if "tool_use_failed" not in str(e):
                                raise

                        print(
                            f"Roadmap attempt {attempt + 1} failed."
                        )

                        print("Error type:", type(e).__name__)

                        if attempt == max_attempts - 1:
                            raise
    
    
            # Step 9: Generate interview questions
    
                interview_response = self.interview_chain.invoke({
                    "student_profile": student_profile,
                    "target_role": target_role,
                    "skill_gaps": skill_gaps
                })
    
    
            # Step 10: Validate interview questions
    
                validate_interview_questions(
                    interview_response.interview_questions
                )
    
    
            # Step 11: Prepare score explanation
    
                score_explanation = career_response.score_explanation
    
                if readiness_score is None:
    
                    score_explanation += (
                        " Overall readiness score is unavailable "
                        "because one or more categories have "
                        "insufficient evidence."
                    )
    
    
            # Step 12: Combine all responses
    
                final_response = CareerAssessment(
    
                    student_summary=profile_response.student_summary,
    
                    target_role=target_role,
    
                    strengths=profile_response.strengths,
    
                    technical_skills=skill_response.technical_skills,
    
                    skill_gaps=skill_response.skill_gaps,
    
                    recommended_roles=career_response.recommended_roles,
    
                    readiness_score=readiness_score,
    
                    score_explanation=score_explanation,
    
                    score_breakdown=career_response.score_breakdown,
    
                    learning_roadmap=sorted(
                        roadmap_response.learning_roadmap,
                        key=lambda item: item.week
                    ),
    
                    interview_questions=(
                        interview_response.interview_questions
                    ),
    
                    limitations=profile_response.limitations
                )
    
                return final_response