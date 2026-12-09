
import streamlit as st
from pdf_generator import create_pdf
from ai_helper import generate_summary


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ResumeCraft",
    page_icon="📄",
    layout="wide"
)

st.title("📄 ResumeCraft")
st.subheader("Create your professional resume in minutes")

if "work_count" not in st.session_state:
    st.session_state.work_count = 1

if "project_count" not in st.session_state:
    st.session_state.project_count = 1

if "professional_summary" not in st.session_state:
    st.session_state.professional_summary = ""


# ---------------- PERSONAL INFORMATION ----------------

st.header("Personal Information")

c1, c2 = st.columns(2)

Name = c1.text_input("First Name")
Family_Name = c2.text_input("Family Name")

Professional_Title = st.text_input("Professional Title")

c1, c2 = st.columns(2)

Email = c1.text_input("Email Address")
Phone = c2.text_input("Phone Number")

Linkedin = st.text_input("LinkedIn URL")
Location = st.text_input("Location")

st.divider()


# ---------------- EDUCATION ----------------

st.header("Education Details")

Highest_Qualification = st.selectbox(
    "Highest Qualification",
    [
        "High School",
        "Diploma",
        "Bachelor's Degree",
        "Master's Degree",
        "PhD"
    ]
)

c1, c2 = st.columns(2)

College_Name = c1.text_input("College / University")
Degree = c2.text_input("Degree + Specialization")

curr = st.checkbox("Currently Studying")

c1, c2 = st.columns(2)

Start_y = c1.date_input("Start Date")

if curr:
    end_date = None
    c2.caption("Currently studying")
else:
    end_date = c2.date_input("Graduation Date")

st.divider()


# ---------------- WORK EXPERIENCE ----------------

st.header("Work Experience")


def add_company():
    st.session_state.work_count += 1


def reset_experience():

    for i in range(st.session_state.work_count):

        for field in [
            "company", "position", "type",
            "description", "current",
            "start_date", "end_date"
        ]:

            key = f"{field}_{i}"

            if key in st.session_state:
                del st.session_state[key]

    st.session_state.work_count = 1


for i in range(st.session_state.work_count):

    st.subheader(f"Experience {i + 1}")

    c1, c2 = st.columns(2)

    c1.text_input("Company Name", key=f"company_{i}")
    c2.text_input("Job Position", key=f"position_{i}")

    st.selectbox(
        "Employment Type",
        [
            "Full-time",
            "Part-time",
            "Internship",
            "Freelance",
            "Contract"
        ],
        key=f"type_{i}"
    )

    st.text_area(
        "Job Description",
        key=f"description_{i}"
    )

    st.checkbox(
        "Currently Working Here",
        key=f"current_{i}"
    )

    c1, c2 = st.columns(2)

    c1.date_input(
        "Start Date",
        key=f"start_date_{i}"
    )

    if not st.session_state[f"current_{i}"]:

        c2.date_input(
            "End Date",
            key=f"end_date_{i}"
        )

    else:
        c2.caption("Currently working here")

    st.divider()


c1, c2 = st.columns(2)

c1.button(
    "➕ Another Company",
    on_click=add_company,
    use_container_width=True
)

c2.button(
    "🔄 Reset Experience",
    on_click=reset_experience,
    use_container_width=True
)

st.divider()


# ---------------- PROJECTS ----------------

st.header("Projects")


def add_project():
    st.session_state.project_count += 1


def reset_project():

    for i in range(st.session_state.project_count):

        for field in [
            "project",
            "tech_used",
            "project_url",
            "project_description"
        ]:

            key = f"{field}_{i}"

            if key in st.session_state:
                del st.session_state[key]

    st.session_state.project_count = 1


for i in range(st.session_state.project_count):

    st.subheader(f"Project {i + 1}")

    st.text_input(
        "Project Name",
        key=f"project_{i}"
    )

    st.text_input(
        "Technologies Used",
        key=f"tech_used_{i}"
    )

    st.text_input(
        "Project URL",
        key=f"project_url_{i}"
    )

    st.text_area(
        "Project Description",
        key=f"project_description_{i}"
    )

    st.divider()


c1, c2 = st.columns(2)

c1.button(
    "➕ Another Project",
    on_click=add_project,
    use_container_width=True
)

c2.button(
    "🔄 Reset Projects",
    on_click=reset_project,
    use_container_width=True
)

st.divider()


# ---------------- SKILLS ----------------

st.header("Skills")

c1, c2 = st.columns(2)

Tech = c1.multiselect(
    "Technical Skills",
    [
        "Python", "Java", "SQL", "HTML/CSS",
        "C++", "NodeJS", "React", "MongoDB",
        "Data Visualization", "Power BI",
        "Excel", "Streamlit"
    ]
)

Soft = c2.multiselect(
    "Soft Skills",
    [
        "Communication",
        "Leadership",
        "Teamwork",
        "Problem Solving",
        "Time Management"
    ]
)

c1, c2 = st.columns(2)

years = c1.slider(
    "Years of Experience",
    0, 20, 1
)

months = c2.slider(
    "Additional Months",
    0, 11, 0
)

st.write(
    f"Experience: {years} Year(s), {months} Month(s)"
)

add = st.text_area("Additional Skills")

st.divider()


# ---------------- AI PROFESSIONAL SUMMARY ----------------

st.header("✨ AI Professional Summary")

st.caption(
    "Generate a professional summary using your resume information."
)

if st.button("✨ Generate Summary with AI", use_container_width=True):

    if not Name or not Professional_Title:

        st.warning("Enter your name and professional title first.")

    elif not Tech and not add:

        st.warning("Add some skills before generating your summary.")

    else:

        try:

            experience_context = []

            for i in range(st.session_state.work_count):

                company = st.session_state.get(
                    f"company_{i}", ""
                )

                position = st.session_state.get(
                    f"position_{i}", ""
                )

                description = st.session_state.get(
                    f"description_{i}", ""
                )

                if company or position:

                    experience_context.append(
                        f"{position} at {company}: {description}"
                    )

            experience_context.append(
                f"Total stated experience: {years} years and {months} months"
            )

            with st.spinner("Gemini is writing your summary..."):

                result = generate_summary(
                    f"{Name} {Family_Name}",
                    Professional_Title,
                    Tech + ([add] if add else []),
                    experience_context
                )

                if not result:
                    raise ValueError("AI returned an empty response.")

                st.session_state.professional_summary = result

            st.success("AI summary generated successfully!")

        except Exception as e:

            st.error(f"AI Generation Error: {e}")


Professional_summary = st.text_area(
    "Professional Summary (You can edit the AI result)",
    key="professional_summary",
    height=160
)

st.caption(
    "You can edit the generated summary before including it in your resume."
)

st.divider()


# ---------------- RESUME PREVIEW ----------------

st.header("Resume Preview")

if st.button("Generate Resume Preview"):

    if not Name or not Family_Name or not Professional_Title or not Email:

        st.error("Please fill in your name, title and email.")

    else:

        st.session_state.show_preview = True


if st.session_state.get("show_preview", False):

    with st.container(border=True):

        st.title(f"{Name} {Family_Name}")
        st.subheader(Professional_Title)

        st.write(Email, "|", Phone, "|", Location)

        if Linkedin:
            st.write("LinkedIn:", Linkedin)

        st.markdown("### Professional Summary")
        st.write(Professional_summary)

        st.markdown("### Education")

        st.write(Highest_Qualification)
        st.write(College_Name)
        st.write(Degree)

        st.write(f"Start: {Start_y}")

        if curr:
            st.write("Currently Studying")
        else:
            st.write(f"Graduation: {end_date}")

        st.markdown("### Work Experience")

        for i in range(st.session_state.work_count):

            company = st.session_state.get(f"company_{i}", "")
            position = st.session_state.get(f"position_{i}", "")
            description = st.session_state.get(f"description_{i}", "")

            if company or position:

                st.write(f"**{position} - {company}**")
                st.write(description)

        st.markdown("### Projects")

        for i in range(st.session_state.project_count):

            project = st.session_state.get(f"project_{i}", "")
            description = st.session_state.get(
                f"project_description_{i}", ""
            )

            if project:

                st.write(f"**{project}**")
                st.write(description)

        st.markdown("### Skills")

        st.write("Technical:", ", ".join(Tech))
        st.write("Soft Skills:", ", ".join(Soft))
        st.write("Additional:", add)


# ---------------- PDF GENERATION ----------------

st.divider()

st.header("Download Resume")

if st.button("📄 Generate PDF", use_container_width=True):

    if not Name or not Family_Name or not Professional_Title or not Email:

        st.error("Please fill in your required personal information.")

    else:

        education_data = {
            "qualification": Highest_Qualification,
            "college": College_Name,
            "degree": Degree,
            "start_date": str(Start_y),
            "end_date": str(end_date) if end_date else "Currently Studying"
        }

        experience_data = []

        for i in range(st.session_state.work_count):

            experience_data.append({

                "company": st.session_state.get(f"company_{i}", ""),
                "position": st.session_state.get(f"position_{i}", ""),
                "employment_type": st.session_state.get(f"type_{i}", ""),
                "description": st.session_state.get(f"description_{i}", ""),
                "start_date": str(
                    st.session_state.get(f"start_date_{i}", "")
                ),
                "end_date": str(
                    st.session_state.get(f"end_date_{i}", "")
                ),
                "currently_working": st.session_state.get(
                    f"current_{i}", False
                )

            })

        projects_data = []

        for i in range(st.session_state.project_count):

            projects_data.append({

                "name": st.session_state.get(f"project_{i}", ""),
                "technologies": st.session_state.get(f"tech_used_{i}", ""),
                "url": st.session_state.get(f"project_url_{i}", ""),
                "description": st.session_state.get(
                    f"project_description_{i}", ""
                )

            })

        resume_data = {

            "name": f"{Name} {Family_Name}",
            "professional_title": Professional_Title,
            "email": Email,
            "phone": Phone,
            "location": Location,
            "linkedin": Linkedin,
            "summary": Professional_summary,

            "education": education_data,

            "experience": [
                exp for exp in experience_data
                if exp["company"] or exp["position"]
            ],

            "projects": [
                project for project in projects_data
                if project["name"]
            ],

            "technical_skills": Tech,
            "soft_skills": Soft,
            "additional_skills": add

        }

        try:

            pdf_bytes = create_pdf(resume_data)

            st.success("Your resume PDF is ready!")

            st.download_button(
                label="⬇️ Download Resume PDF",
                data=pdf_bytes,
                file_name="My_Resume.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"PDF Generation Error: {e}")
