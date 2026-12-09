
import streamlit as st
from ai_helper import generate_summary

st.set_page_config(page_title="ResumeCraft AI")

st.title("ResumeCraft AI")
st.subheader("AI Professional Summary Generator")

name = st.text_input("Your Name")
job = st.text_input("Target Job")
skills = st.text_input("Your Skills")
experience = st.text_input("Experience Level")

if st.button("Generate Summary"):

    if not name or not job or not skills:
        st.warning("Please fill in all required fields.")

    else:
        with st.spinner("AI is generating your summary..."):

            try:
                result = generate_summary(
                    name,
                    job,
                    skills,
                    experience
                )

                st.success("Summary generated!")
                st.text_area(
                    "Your AI Summary",
                    value=result,
                    height=180
                )

            except Exception as e:
                st.error(f"AI Error: {e}")
