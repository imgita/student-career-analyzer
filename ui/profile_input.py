import streamlit as st


def render_profile_form():

    st.header("Student Profile Information")

    with st.form("student_profile_form"):

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input(
                "Student Name"
            )

            year = st.selectbox(
                "Academic Year",
                [
                    "First Year",
                    "Second Year",
                    "Third Year",
                    "Final Year",
                    "Graduated"
                ]
            )

        with col2:

            education = st.text_input(
                "Education",
                placeholder="B.Tech Computer Science"
            )

            cgpa = st.text_input(
                "CGPA",
                placeholder="7.8 out of 10"
            )

        skills = st.text_area(
            "Technical Skills",
            placeholder="Python, SQL, Pandas, Machine Learning"
        )

        projects = st.text_area(
            "Projects",
            placeholder="Describe your projects, tools and results"
        )

        internship = st.text_area(
            "Internship Experience",
            placeholder="Company, role and responsibilities"
        )

        certifications = st.text_area(
            "Certifications",
            placeholder="Courses or certifications completed"
        )

        problem_solving = st.text_area(
            "Problem-solving Skills",
            placeholder="Coding challenges, hackathons, problem-solving examples"
        )

        communication = st.text_area(
            "Communication and Interview Preparation",
            placeholder="Presentations, teamwork, mock interviews"
        )

        portfolio = st.text_area(
            "Resume and Portfolio Evidence",
            placeholder="GitHub projects, resume and portfolio details"
        )

        target_role = st.text_input(
            "Target Job Role",
            placeholder="Data Analyst"
        )

        submitted = st.form_submit_button(
            "Analyze Student Profile",
            type="primary",
            use_container_width=True
        )

    if submitted:
        st.write("Name:", repr(name))
        st.write("Education:", repr(education))
        st.write("Skills:", repr(skills))
        st.write("Target Job Role:", repr(target_role))

        required_fields = {
            "Student Name": name,
            "Education": education,
            "Technical Skills": skills,
            "Target Job Role": target_role
        }

        missing_fields = [
            field
            for field, value in required_fields.items()
            if not value.strip()
        ]

        if missing_fields:

            st.error(
                "Please enter: " + ", ".join(missing_fields)
            )

            return None, None

        

        student_profile = f"""
Name: {name}
Education: {education}
Academic Year: {year}
CGPA: {cgpa or 'Not provided'}
Technical Skills: {skills}
Projects: {projects or 'Not provided'}
Internship: {internship or 'Not provided'}
Certifications: {certifications or 'Not provided'}
Problem-solving Skills: {problem_solving or 'Not provided'}
Communication and Interview Preparation: {communication or 'Not provided'}
Resume and Portfolio Evidence: {portfolio or 'Not provided'}
"""

        return student_profile, target_role.strip()

    return None, None