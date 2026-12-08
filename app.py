
import streamlit as st
from pdf_generator import create_pdf
st.set_page_config(
    page_title="ResumeCraft",
    page_icon="📄",
    layout="wide"
)

st.title("📄 ResumeCraft")
st.subheader("Create your professional resume in minutes")

if "show_resume" not in st.session_state:
    st.session_state.show_resume = False

#personal info

st.header("Personal Information")

c1, c2 = st.columns(2)
Name = c1.text_input("First Name")
Family_Name = c2.text_input("Family Name")
Professional_Title = st.text_input("Professional Title")

c3, c4 = st.columns(2)
Email = c3.text_input("Email Address")
Phone = c4.text_input("Phone Number")
Linkedin = st.text_input("LinkedIn URL")

Professional_summary = st.text_area(
    "Professional Summary",
    height=120
)

st.divider()


# EDUCATION 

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
College_Name = c1.text_input("College / University Name")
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


#WORK EXPERIENCE

st.header("Work Experience")

if "work_count" not in st.session_state:
    st.session_state.work_count = 1

def add_company():
    st.session_state.work_count += 1
def reset_experience():
    for i in range(st.session_state.work_count):

        fields = [
            "company", "position", "type",
            "description", "current",
            "start_date", "end_date"
        ]

        for field in fields:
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
        ["Full-time", "Part-time", "Internship",
         "Freelance", "Contract"],
        key=f"type_{i}"
    )

    st.text_area(
        "Job Description",
        key=f"description_{i}"
    )

    currently_working = st.checkbox(
        "Currently Working Here",
        key=f"current_{i}"
    )

    c1, c2 = st.columns(2)
    c1.date_input("Start Date", key=f"start_date_{i}")
    if not currently_working:
        c2.date_input("End Date", key=f"end_date_{i}")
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


#PROJECTS 
st.header("Projects")

if "project_count" not in st.session_state:
    st.session_state.project_count = 1


def add_project():
    st.session_state.project_count += 1
def reset_project():

    for i in range(st.session_state.project_count):

        fields = [
            "project",
            "tech_used",
            "project_url",
            "project_description"
        ]

        for field in fields:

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

#SKILLS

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
add = st.text_area("Additional Skills")
st.divider()


#GENERATE RESUME

st.header("Resume Preview")
if st.button("📄 Generate Resume", use_container_width=True):

    if not Name or not Family_Name or not Professional_Title or not Email:
        st.error("Please fill in your name, professional title and email.")
    elif "@" not in Email or "." not in Email:
        st.error("Please enter a valid email address.")
    else:
        st.session_state.show_resume = True

#RESUME PREVIEW
if st.session_state.show_resume:
    st.success("Resume generated successfully!")
    
    with st.container(border=True):

        # HEADER
        st.title(f"{Name} {Family_Name}")
        st.subheader(Professional_Title)
        st.markdown("### Contact Information")

        c1, c2 = st.columns(2)
        c1.write(f"📧 {Email}")
        c1.write(f"📞 {Phone}")
        c2.write(f"🔗 {Linkedin}")

        if Professional_summary:

            st.markdown("### Professional Summary")
            st.write(Professional_summary)

        # EDUCATION

        st.markdown("### Education")

        st.write(f"**Qualification:** {Highest_Qualification}")
        st.write(f"**Institution:** {College_Name}")
        st.write(f"**Degree:** {Degree}")
        st.write(f"**Start Date:** {Start_y}")

        if curr:
            st.write("Currently Studying")
        else:
            st.write(f"**Graduation Date:** {end_date}")

        # EXPERIENCE

        st.markdown("### Work Experience")

        has_experience = False

        for i in range(st.session_state.work_count):

            company = st.session_state.get(f"company_{i}", "")
            position = st.session_state.get(f"position_{i}", "")
            emp_type = st.session_state.get(f"type_{i}", "")
            description = st.session_state.get(f"description_{i}", "")
            current = st.session_state.get(f"current_{i}", False)
            start = st.session_state.get(f"start_date_{i}", "")
            end = st.session_state.get(f"end_date_{i}", "")

            if company or position:

                has_experience = True

                st.write(f"**{position} - {company}**")
                st.caption(emp_type)

                st.write(f"Start Date: {start}")

                if current:
                    st.write("Currently Working")
                else:
                    st.write(f"End Date: {end}")

                st.write(description)

        if not has_experience:
            st.write("No work experience added.")

        # PROJECTS

        st.markdown("### Projects")

        has_projects = False

        for i in range(st.session_state.project_count):

            project = st.session_state.get(f"project_{i}", "")
            tech = st.session_state.get(f"tech_used_{i}", "")
            url = st.session_state.get(f"project_url_{i}", "")
            desc = st.session_state.get(f"project_description_{i}", "")

            if project:

                has_projects = True

                st.write(f"**{project}**")
                st.write(f"Technologies: {tech}")
                st.write(desc)

                if url.startswith(("https://", "http://")):
                    st.markdown(f"[View Project]({url})")
                elif url:
                    st.write(f"Project URL: {url}")

        if not has_projects:
            st.write("No projects added.")

        # SKILLS

        st.markdown("### Skills")

        st.write("**Technical Skills:**", ", ".join(Tech))
        st.write("**Soft Skills:**", ", ".join(Soft))

        st.write(
            f"**Experience:** {years} Years, {months} Months"
        )

        if add:
            st.write("**Additional Skills:**", add)

    if st.button("Clear Resume Preview"):
        st.session_state.show_resume = False
        st.rerun()


# ---------------- PDF GENERATION ----------------

st.divider()
st.header("Download Your Resume")

if st.button("Generate PDF", use_container_width=True):

    if not Name or not Family_Name or not Professional_Title or not Email:
        st.error("Please fill in your required information.")

    else:

        # Collect education
        education_data = {
            "qualification": Highest_Qualification,
            "college": College_Name,
            "degree": Degree,
            "start_date": str(Start_y),
            "end_date": str(end_date) if end_date else "Currently Studying"
        }

        # Collect work experience
        experience_data = []

        for i in range(st.session_state.work_count):

            experience_data.append({
                "company": st.session_state.get(f"company_{i}", ""),
                "position": st.session_state.get(f"position_{i}", ""),
                "employment_type": st.session_state.get(f"type_{i}", ""),
                "description": st.session_state.get(f"description_{i}", ""),
                "start_date": str(st.session_state.get(f"start_date_{i}", "")),
                "end_date": str(st.session_state.get(f"end_date_{i}", "")),
                "currently_working": st.session_state.get(f"current_{i}", False)
            })

        # Collect projects
        projects_data = []

        for i in range(st.session_state.project_count):

            projects_data.append({
                "name": st.session_state.get(f"project_{i}", ""),
                "technologies": st.session_state.get(f"tech_used_{i}", ""),
                "url": st.session_state.get(f"project_url_{i}", ""),
                "description": st.session_state.get(f"project_description_{i}", "")
            })

        # Main resume dictionary
        resume_data = {

            "name": f"{Name} {Family_Name}",
            "professional_title": Professional_Title,
            "email": Email,
            "phone": Phone,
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

        # Generate PDF
        try:

            pdf_bytes = create_pdf(resume_data)

            st.success("Your resume is ready!")

            st.download_button(
                label="⬇️ Download Resume PDF",
                data=pdf_bytes,
                file_name=f"{Name}_Resume.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"PDF generation failed: {e}")
