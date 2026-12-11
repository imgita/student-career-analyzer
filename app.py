import streamlit as st

from ui.results_dashboard import render_results_dashboard

from config.settings import APP_NAME, APP_VERSION

from ui.profile_input import render_profile_form

from services.career_analyzer import CareerAnalyzer


# Page configuration

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🎓",
    layout="wide"
)


# Application title

st.title("🎓 Student Career Analyzer")

st.subheader(
    "AI-Powered Career Guidance and Placement Preparation"
)

st.info(
    "This application uses an external AI service. "
    "Please avoid entering confidential or sensitive "
    "personal information."
)


# Sidebar

st.sidebar.title("About Application")

st.sidebar.write(f"Version: {APP_VERSION}")

st.sidebar.write("Powered by GA ")



# Initialize session state

if "career_result" not in st.session_state:

    st.session_state["career_result"] = None


# Student profile input form

student_profile, target_role = render_profile_form()


# Execute career analysis

if student_profile is not None and target_role is not None:

    # Clear previous results

    st.session_state["career_result"] = None

    try:

        with st.spinner(
            "Analyzing student profile. Please wait..."
        ):

            analyzer = CareerAnalyzer()

            response = analyzer.analyze(
                student_profile=student_profile,
                target_role=target_role
            )

            st.session_state["career_result"] = response

        st.success(
            "Career analysis completed successfully!"
        )

    except Exception:
        st.error(
            "Career analysis failed. "
            "Please try again after some time."
        )

# Display career assessment results

if st.session_state["career_result"] is not None:

    result = st.session_state["career_result"]

    render_results_dashboard(result)