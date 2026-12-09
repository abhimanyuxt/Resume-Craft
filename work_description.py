
import streamlit as st
from google import genai


def work_description(company, position, employment_type, responsibilities):

    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    prompt = f"""
    Improve the following work experience for a professional resume.

    Company: {company}
    Job Title: {position}
    Employment Type: {employment_type}

    Original Responsibilities:
    {responsibilities}

    Requirements:
    - Write 3-4 professional bullet points.
    - Use strong action verbs.
    - Make the content ATS-friendly.
    - Highlight responsibilities and achievements.
    - Do not invent achievements, numbers or qualifications.
    - Preserve the original meaning.
    - Return only the improved bullet points.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
