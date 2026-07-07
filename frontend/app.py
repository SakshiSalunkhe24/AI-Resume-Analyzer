import streamlit as st
import requests


st.set_page_config(page_title="AI Resume Analyzer")

st.title("AI Resume Analyzer + Job Match System")

st.write("Upload your resume and compare it with a job description")


# Upload Resume
resume_file = st.file_uploader(
    "Upload Resume PDF",
    type=['pdf']
)

# Job Description
job_description = st.text_area(
    "Paste Job Description"
)


if st.button("Analyze Resume"):

    if resume_file and job_description:

        with st.spinner("Analyzing Resume..."):

            files = {
                'resume': resume_file
            }

            data = {
                'job_description': job_description
            }


            response = requests.post(
                'http://127.0.0.1:8000/analyze',
                files=files,
                data=data
            )


            try:
               result = response.json()

            except requests.exceptions.JSONDecodeError:
                 st.error("Backend did not return valid JSON")
                 st.stop()

            if not result.get("success"):
               st.error(result.get("error"))
               st.stop()

            st.header("Analysis Results")


            # Match Score
            score = result['match_score']

            st.subheader(f"Match Score: {score}%")

            st.progress(min(int(score), 100))


            # Resume Skills
            st.subheader("Resume Skills")

            if result['resume_skills']:
                for skill in result['resume_skills']:
                    st.success(skill)
            else:
                st.warning("No skills found")


            # Job Skills
            st.subheader("Required Job Skills")

            if result['job_skills']:
                for skill in result['job_skills']:
                    st.info(skill)


            # Missing Skills
            st.subheader("Missing Skills")

            if result['missing_skills']:
                for skill in result['missing_skills']:
                    st.error(skill)
            else:
                st.success("No missing skills detected")


            # Suggestions
            st.subheader("Suggestions")

            if result['suggestions']:
                for suggestion in result['suggestions']:
                    st.write(f"• {suggestion}")
            else:
                st.write("Your resume looks good for this role")

    else:
        st.warning("Please upload resume and job description")

