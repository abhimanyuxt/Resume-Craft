
import streamlit as st
from google import genai


def generate_summary(name, job_title, skills, experience):

    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    prompt = f"""
    Create a professional resume summary.

    Name: {name}
    Target Job: {job_title}
    Skills: {skills}
    Experience: {experience}

    Requirements:
    - Write 3-4 sentences.
    - Use professional language.
    - Make it ATS-friendly.
    - Do not invent qualifications.
    - Return only the summary.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
