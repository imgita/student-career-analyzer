from utils.report_generator import (
    generate_pdf_report,
    generate_json_report
)
import streamlit as st

from parsers.output_schemas import CareerAssessment


def render_overview(result: CareerAssessment):

    st.subheader("Student Summary")

    st.write(result.student_summary)

    st.write("Target Job Role:", result.target_role)

    st.divider()

    st.subheader("Placement Readiness Breakdown")

    for item in result.score_breakdown:

        st.write(f"**{item.category}**")

        if item.score is not None:

            st.progress(
                item.score / 100,
                text=f"Score: {item.score}/100"
            )

        else:

            st.warning("Insufficient Evidence")

        st.caption(f"Weight: {item.weight}%")

        st.write(item.evidence)

    st.subheader("Score Explanation")

    st.write(result.score_explanation)

def render_strengths(result: CareerAssessment):

    st.subheader("Student Strengths")

    for item in result.strengths:

        with st.container(border=True):

            st.markdown(f"### {item.skill}")

            st.write(item.description)

            st.write("**Evidence:**", item.evidence)

def render_skills(result: CareerAssessment):

    st.subheader("Technical Skill Analysis")

    skill_data = [
        item.model_dump()
        for item in result.technical_skills
    ]

    st.dataframe(
        skill_data,
        width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Skill Gap Analysis")

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_gaps = sorted(
        result.skill_gaps,
        key=lambda item: priority_order.get(
            item.role_importance, 4
        )
    )

    for item in sorted_gaps:

        with st.container(border=True):

            st.markdown(f"### {item.skill_name}")

            if item.role_importance == "High":

                st.error("High Priority")

            elif item.role_importance == "Medium":

                st.warning("Medium Priority")

            else:

                st.info("Low Priority")

            st.write(
                "**Current Evidence:**",
                item.current_evidence
            )

            st.write(
                "**Recommendation:**",
                item.recommendation
            )

def render_career_roles(result: CareerAssessment):

    st.subheader("Recommended Career Roles")

    for index, item in enumerate(
        result.recommended_roles, start=1
    ):

        with st.container(border=True):

            st.markdown(
                f"### {index}. {item.job_title}"
            )

            st.write("**Why this role?**")

            st.write(item.reason)

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("**Existing Skills**")

                for skill in item.existing_skills:

                    st.write(f"• {skill}")

            with col2:

                st.markdown("**Missing Skills**")

                for skill in item.missing_skills:

                    st.write(f"• {skill}")

            st.markdown("**Preparation Strategy**")

            st.write(item.preparation)

def render_roadmap(result: CareerAssessment):

    st.subheader("Personalized Learning Roadmap")

    for item in result.learning_roadmap:

        with st.expander(
            f"Week {item.week}: {item.skill_to_learn}"
        ):

            st.write("**Priority:**", item.priority)

            st.write("**Duration:**", item.duration)

            st.write(
                "**Why Important:**",
                item.why_important
            )

            st.write(
                "**Learning Activity:**",
                item.learning_activity
            )

            st.write(
                "**Expected Outcome:**",
                item.expected_outcome
            )

def render_interview(result: CareerAssessment):

    st.subheader("Interview Preparation")

    categories = [
        "Technical",
        "Programming",
        "Project",
        "HR"
    ]

    for category in categories:

        st.markdown(f"### {category} Questions")

        questions = [
            item
            for item in result.interview_questions
            if item.category == category
        ]

        for index, item in enumerate(
            questions, start=1
        ):

            with st.expander(
                f"Q{index}. {item.question}"
            ):

                st.markdown("**Expected Answer Points**")

                for point in item.expected_answer_points:

                    st.write(f"• {point}")

def render_limitations(result: CareerAssessment):

    st.subheader("Assessment Limitations")

    for item in result.limitations:

        st.warning(item)

    st.info(
        "This assessment is AI-generated and based "
        "on the information provided by the student. "
        "It should be used as guidance, not as a "
        "guarantee of placement or employment."
    )

def render_download_buttons(result: CareerAssessment):

    st.divider()

    st.subheader("Download Career Assessment Report")

    pdf_data = generate_pdf_report(result)

    json_data = generate_json_report(result)

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            label="Download PDF Report",
            data=pdf_data,
            file_name="career_assessment.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    with col2:

        st.download_button(
            label="Download JSON Report",
            data=json_data,
            file_name="career_assessment.json",
            mime="application/json",
            use_container_width=True
        )


def render_results_dashboard(result: CareerAssessment):

    st.divider()

    st.header("Career Assessment Results")

    # Dashboard metrics

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        score = (
            f"{result.readiness_score}/100"
            if result.readiness_score is not None
            else "N/A"
        )

        st.metric(
            "Placement Readiness",
            score
        )

    with col2:

        st.metric(
            "Recommended Roles",
            len(result.recommended_roles)
        )

    with col3:

        st.metric(
            "Skill Gaps",
            len(result.skill_gaps)
        )

    with col4:

        st.metric(
            "Learning Weeks",
            len(result.learning_roadmap)
        )

    if result.readiness_score is None:

        st.warning(
            "Overall readiness score is unavailable "
            "due to insufficient evidence."
        )

    st.divider()

    # Dashboard tabs

    tabs = st.tabs([
        "Overview",
        "Strengths",
        "Skills",
        "Career Roles",
        "Learning Roadmap",
        "Interview",
        "Limitations"
    ])

    with tabs[0]:

        render_overview(result)

    with tabs[1]:

        render_strengths(result)

    with tabs[2]:

        render_skills(result)

    with tabs[3]:

        render_career_roles(result)

    with tabs[4]:

        render_roadmap(result)

    with tabs[5]:

        render_interview(result)

    with tabs[6]:

        render_limitations(result)

    render_download_buttons(result)