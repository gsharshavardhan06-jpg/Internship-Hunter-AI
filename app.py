
import streamlit as st
from services.gemini_service import generate_response
from agents.hunter_agent import search_multiple_companies
from utils.pdf_parser import extract_pdf_text
from agents.resume_agent import analyze_resume
from agents.matching_agent import match_resume_to_job
from agents.skill_gap_agent import analyze_skill_gap
from agents.supervisor import career_graph
from agents.interview_agent import generate_interview_questions, evaluate_answer

from agents.career_writer_agent import optimize_resume, generate_cover_letter
from services.database import (
    add_application,
    get_applications,
    update_application,
    delete_application
)
from agents.github_agent import analyze_github
from agents.scam_detector_agent import detect_scam_risk
from services.database import CLOUD_MODE
st.set_page_config(
    page_title="Internship Hunter AI",
    page_icon="🎯",
    layout="wide"
)

# Sidebar navigation
st.sidebar.title("🎯 Internship Hunter AI")
st.sidebar.caption("Your AI Career Companion")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Internship Hunter",
        "Resume Analyzer",
        "AI Job Matching",
        "Skill Gap Analysis",
        "Interview Coach",
        "Resume & Cover Letter",
        "Application Tracker",
        "GitHub Intelligence",
        "Scam Risk Detector",
        "AI Career Workflow",
        "AI Career Assistant"
    ]
)

# ==============================
# DASHBOARD
# ==============================


# ==============================
# DASHBOARD
# ==============================

if page == "Dashboard":

    st.title("🎯 Internship Hunter AI")

    st.markdown(
        "Your intelligent internship discovery "
        "and career development platform."
    )

    internships = st.session_state.get("internships", [])

    applications = get_applications()

    # Live statistics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Internships Discovered",
        len(internships)
    )

    col2.metric(
        "Saved Applications",
        len(applications)
    )

    col3.metric(
        "Applied Internships",
        sum(
            a["status"] == "Applied"
            for a in applications
        )
    )

    col4.metric(
        "Active Interviews",
        sum(
            a["status"] == "Interview"
            for a in applications
        )
    )

    st.divider()

    # Application statistics
    st.subheader("📊 Application Statistics")

    statuses = [
        "Saved",
        "Applied",
        "Shortlisted",
        "Interview",
        "Selected",
        "Rejected"
    ]

    status_counts = {
        status: sum(
            a["status"] == status
            for a in applications
        )
        for status in statuses
    }

    if applications:

        st.bar_chart(status_counts)

    else:

        st.info("No applications tracked yet.")

    st.divider()

    st.subheader("🚀 Explore AI Career Tools")

    features = [
        (
            "🔍 Internship Hunter",
            "Discover live internship opportunities."
        ),
        (
            "📄 Resume Analyzer",
            "Analyze your resume using AI."
        ),
        (
            "🎯 AI Job Matching",
            "Compare your skills with job requirements."
        ),
        (
            "📚 Skill Gap Analysis",
            "Generate personalized learning roadmaps."
        ),
        (
            "🎤 Interview Coach",
            "Practice AI-powered mock interviews."
        ),
        (
            "📝 Resume & Cover Letter",
            "Generate tailored application documents."
        ),
        (
            "📋 Application Tracker",
            "Track your internship applications."
        ),
        (
            "💻 GitHub Intelligence",
            "Analyze your technical portfolio."
        ),
        (
            "🛡️ Scam Risk Detector",
            "Identify suspicious internship offers."
        ),
        (
            "🔄 AI Career Workflow",
            "Run a coordinated LangGraph workflow."
        ),
        (
            "🤖 AI Career Assistant",
            "Get personalized career guidance."
        )
    ]

    for i in range(0, len(features), 2):

        columns = st.columns(2)

        for j in range(2):

            if i + j < len(features):

                title, description = features[i + j]

                with columns[j]:

                    with st.container(border=True):

                        st.subheader(title)
                        st.write(description)

    st.divider()

    st.subheader("⚙️ Technology Stack")

    st.markdown(
        "**Python · Streamlit · Gemini AI · LangGraph "
        "· SQLite · GitHub API · Greenhouse API**"
    )

    st.caption(
        "Internship Hunter AI | Version 1.0"
    )





# ==============================
# INTERNSHIP HUNTER
# ==============================

elif page == "Internship Hunter":

    st.title("🔍 Internship Hunter")
    st.write("Discover real internship opportunities.")

    companies = st.multiselect(
        "Select companies",
        [
            "airbnb", "stripe", "figma",
            "cloudflare", "gitlab", "reddit"
        ],
        default=[
            "airbnb", "stripe", "figma", "cloudflare"
        ]
    )

    if st.button("Search Internships"):

        if companies:

            with st.spinner("Searching internships..."):

                st.session_state["internships"] = (
                    search_multiple_companies(companies)
                )

        else:
            st.warning("Please select a company.")

    internships = st.session_state.get("internships", [])

    keyword = st.text_input(
        "Search by role",
        placeholder="AI, Software, Python..."
    )

    location = st.text_input(
        "Search by location",
        placeholder="India, Bengaluru, Remote..."
    )

    filtered_jobs = [
        job for job in internships
        if keyword.lower() in
        (job.get("title") or "").lower()
        and location.lower() in
        (job.get("location") or "").lower()
    ]

    st.metric("Internships Found", len(filtered_jobs))

    for job in filtered_jobs:

        with st.container(border=True):

            st.subheader(job["title"])
            st.write("🏢 Company:", job["company"].title())
            st.write("📍 Location:", job["location"])

            if job.get("apply_url"):

                st.link_button(
                    "View & Apply",
                    job["apply_url"]
                )

    if not filtered_jobs:
        st.info("Search internships or change your filters.")


# ==============================
# AI RESUME ANALYZER
# ==============================

elif page == "Resume Analyzer":

    st.title("📄 AI Resume Intelligence")

    st.write(
        "Upload your resume and receive "
        "AI-powered career insights."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="resume_pdf_uploader"
    )

    if uploaded_file is not None:

        if st.button("Extract Resume Text"):

            st.session_state.pop("resume_text", None)
            st.session_state.pop("resume_analysis", None)

            try:

                uploaded_file.seek(0)
                resume_text = extract_pdf_text(uploaded_file)

                if resume_text.strip():

                    st.session_state["resume_text"] = resume_text
                    st.success("Resume extracted successfully!")

                else:
                    st.warning("No readable text found.")

            except Exception as e:
                st.error(f"Unable to read PDF: {e}")

    if st.session_state.get("resume_text"):

        with st.expander("View Extracted Resume"):

            st.text_area(
                "Resume Content",
                st.session_state["resume_text"],
                height=300,
                disabled=True
            )

        st.metric(
            "Total Words",
            len(st.session_state["resume_text"].split())
        )

        st.divider()

        st.info(
            "AI analysis sends your resume text to Gemini. "
            "Remove sensitive personal information first."
        )

        consent = st.checkbox(
            "I agree to send my resume text to Gemini.",
            key="resume_consent"
        )

        if st.button(
            "Analyze Resume with AI",
            disabled=not consent
        ):

            with st.spinner("AI is analyzing your resume..."):

                try:

                    analysis = analyze_resume(
                        st.session_state["resume_text"]
                    )

                    st.session_state["resume_analysis"] = analysis

                    st.success("Resume analysis completed!")

                except Exception:
                    st.error("AI analysis failed. Please try again.")

        if st.session_state.get("resume_analysis"):

            st.subheader("📊 AI Resume Analysis Report")

            st.markdown(
                st.session_state["resume_analysis"]
            )

            st.download_button(
                "Download Analysis Report",
                data=st.session_state["resume_analysis"],
                file_name="resume_analysis.md",
                mime="text/markdown"
            )

        if st.button("Clear Resume"):

            st.session_state.pop("resume_text", None)
            st.session_state.pop("resume_analysis", None)
            st.rerun()


# ==============================
# AI JOB MATCHING
# ==============================

elif page == "AI Job Matching":

    st.title("🎯 AI Internship Matching")

    st.write(
        "Compare your resume with real internship "
        "requirements using artificial intelligence."
    )

    resume_text = st.session_state.get("resume_text", "")

    internships = st.session_state.get("internships", [])

    if not resume_text:

        st.warning(
            "Please upload and extract your resume "
            "in the Resume Analyzer section."
        )

    elif not internships:

        st.warning(
            "Please search for internships "
            "in the Internship Hunter section."
        )

    else:

        st.success("Resume and internship data available!")

        selected_index = st.selectbox(
            "Select an internship",
            range(len(internships)),
            format_func=lambda i: (
                f"{internships[i]['title']} - "
                f"{internships[i]['company'].title()}"
            )
        )

        selected_job = internships[selected_index]

        st.subheader(selected_job["title"])

        st.write("Company:", selected_job["company"].title())
        st.write("Location:", selected_job["location"])

        description = selected_job.get("description", "")

        with st.expander("View Job Description"):
            st.write(description or "Description unavailable.")

        st.info(
            "Matching sends your resume and the job "
            "description to Gemini for skill extraction."
        )

        consent = st.checkbox(
            "I agree to AI processing of my resume.",
            key="matching_consent"
        )

        if st.button(
            "Calculate AI Match Score",
            disabled=not consent or not description
        ):

            with st.spinner("Analyzing internship compatibility..."):

                try:

                    result = match_resume_to_job(
                        resume_text,
                        description
                    )

                    st.session_state["match_result"] = result
                    st.session_state["matched_job"] = selected_job
                    st.session_state["matched_resume"] = resume_text

                except Exception as e:

                    st.error(f"Matching failed: {e}")

        result = st.session_state.get("match_result")

        if (
            result
            and st.session_state.get("matched_job") == selected_job
            and st.session_state.get("matched_resume") == resume_text
        ):

            st.divider()

            st.subheader("📊 Internship Match Report")

            score = result["match_score"]

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Match Score",
                f"{score}%" if score is not None else "N/A"
            )

            col2.metric(
                "Matched Skills",
                result["total_matched_skills"]
            )

            col3.metric(
                "Missing Skills",
                len(result["missing_skills"])
            )

            if score is not None:

                st.progress(score / 100)

            left, right = st.columns(2)

            with left:

                st.subheader("✅ Matched Skills")

                for skill in result["matched_skills"]:
                    st.success(skill.title())

            with right:

                st.subheader("📚 Skills to Improve")

                for skill in result["missing_skills"]:
                    st.warning(skill.title())

            st.caption(
                "This score measures extracted technical "
                "skill overlap, not your hiring probability."
            )

        if selected_job.get("apply_url"):

            st.link_button(
                "View Official Internship",
                selected_job["apply_url"]
            )

# ==============================
# SKILL GAP ANALYSIS
# ==============================

elif page == "Skill Gap Analysis":

    st.title("📊 AI Skill Gap Analyzer")

    st.write(
        "Identify your missing skills and generate "
        "a personalized learning roadmap."
    )

    match_result = st.session_state.get("match_result")
    matched_job = st.session_state.get("matched_job")
    resume_text = st.session_state.get("resume_text")

    if (
        not match_result
        or not matched_job
        or not resume_text
        or st.session_state.get("matched_resume") != resume_text
    ):

        st.warning(
            "Please calculate an internship match score "
            "in the AI Job Matching section first."
        )

    else:

        st.subheader("Target Internship")

        st.write("Role:", matched_job["title"])
        st.write("Company:", matched_job["company"].title())

        score = match_result["match_score"]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Match Score",
            f"{score}%" if score is not None else "N/A"
        )

        col2.metric(
            "Matched Skills",
            len(match_result["matched_skills"])
        )

        col3.metric(
            "Missing Skills",
            len(match_result["missing_skills"])
        )

        st.divider()

        st.subheader("📚 Skills You Need to Learn")

        if score is None:

            st.warning("Not enough requirements to assess skill gaps.")

        elif match_result["missing_skills"]:

            for skill in match_result["missing_skills"]:

                st.warning(skill.title())

        else:

            st.success("All extracted required skills are matched!")

        st.divider()

        st.caption(
            "The selected role, skill lists and match score "
            "will be sent to Gemini to generate your roadmap."
        )

        roadmap_context = {
            "job": matched_job,
            "result": match_result
        }

        if st.button(
            "Generate Personalized Learning Roadmap",
            disabled=score is None
        ):

            with st.spinner("Creating your learning roadmap..."):

                try:

                    roadmap = analyze_skill_gap(
                        match_result,
                        matched_job["title"]
                    )

                    st.session_state["skill_roadmap"] = roadmap
                    st.session_state["roadmap_context"] = roadmap_context

                    st.success("Learning roadmap generated!")

                except Exception:

                    st.error("Unable to generate roadmap. Try again.")

        if (
            st.session_state.get("skill_roadmap")
            and st.session_state.get("roadmap_context") == roadmap_context
        ):

            st.subheader("🚀 Your Personalized Roadmap")

            st.markdown(
                st.session_state["skill_roadmap"]
            )

            st.download_button(
                "Download Learning Roadmap",
                data=st.session_state["skill_roadmap"],
                file_name="learning_roadmap.md",
                mime="text/markdown"
            )



# ==============================
# AI CAREER WORKFLOW
# ==============================

elif page == "AI Career Workflow":

    st.title("🧠 AI Career Workflow")

    st.write(
        "Run a complete career intelligence workflow "
        "powered by LangGraph and Gemini AI."
    )

    resume_text = st.session_state.get("resume_text", "")
    internships = st.session_state.get("internships", [])

    if not resume_text:

        st.warning("Please upload and extract your resume first.")

    elif not internships:

        st.warning("Please search for internships first.")

    else:

        st.success("Resume and internship data available!")

        selected_index = st.selectbox(
            "Choose your target internship",
            range(len(internships)),
            format_func=lambda i: (
                f"{internships[i]['title']} - "
                f"{internships[i]['company'].title()}"
            ),
            key="workflow_job"
        )

        selected_job = internships[selected_index]

        description = selected_job.get("description", "")

        st.write("Company:", selected_job["company"].title())
        st.write("Location:", selected_job["location"])

        with st.expander("View Job Description"):
            st.write(description or "Description unavailable.")

        st.info(
            "This workflow sends your resume and job "
            "description to Gemini for AI processing."
        )

        consent = st.checkbox(
            "I agree to AI processing of my resume.",
            key="workflow_consent"
        )

        if st.button(
            "Run AI Career Workflow",
            disabled=not consent or not description
        ):

            with st.spinner("Executing LangGraph workflow..."):

                try:

                    initial_state = {
                        "resume_text": resume_text,
                        "job_title": selected_job["title"],
                        "job_description": description
                    }

                    result = career_graph.invoke(initial_state)

                    st.session_state["workflow_result"] = result
                    st.session_state["workflow_selected_job"] = selected_job

                    st.success("Workflow completed successfully!")

                except Exception as e:

                    st.error(f"Workflow failed: {e}")

        result = st.session_state.get("workflow_result")

        if (
            result
            and result.get("resume_text") == resume_text
            and st.session_state.get("workflow_selected_job")
            == selected_job
        ):

            match = result["match_result"]

            score = match["match_score"]

            st.divider()

            st.header("📊 Career Intelligence Report")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Match Score",
                f"{score}%" if score is not None else "N/A"
            )

            col2.metric(
                "Matched Skills",
                len(match["matched_skills"])
            )

            col3.metric(
                "Missing Skills",
                len(match["missing_skills"])
            )

            if score is not None:
                st.progress(score / 100)

            tab1, tab2, tab3 = st.tabs([
                "Resume Analysis",
                "Skill Matching",
                "Learning Roadmap"
            ])

            with tab1:

                st.markdown(result["resume_analysis"])

            with tab2:

                st.subheader("Matched Skills")

                for skill in match["matched_skills"]:
                    st.success(skill)

                st.subheader("Missing Skills")

                for skill in match["missing_skills"]:
                    st.warning(skill)

            with tab3:

                st.markdown(result["skill_roadmap"])

            report = (
                "# Career Intelligence Report\n\n"
                + "## Resume Analysis\n\n"
                + result["resume_analysis"]
                + "\n\n## Match Score\n\n"
                + str(score)
                + "\n\n## Matched Skills\n\n"
                + ", ".join(match["matched_skills"])
                + "\n\n## Missing Skills\n\n"
                + ", ".join(match["missing_skills"])
                + "\n\n## Learning Roadmap\n\n"
                + result["skill_roadmap"]
            )

            st.download_button(
                "Download Complete Report",
                data=report,
                file_name="career_intelligence_report.md",
                mime="text/markdown"
            )


# ==============================
# AI INTERVIEW COACH
# ==============================

elif page == "Interview Coach":

    st.title("🎤 AI Mock Interview Coach")

    st.write(
        "Practice internship interviews and receive "
        "personalized AI feedback."
    )

    job_title = st.text_input(
        "Enter your target role",
        value="AI/ML Intern"
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    number = st.selectbox(
        "Number of Questions",
        [3, 5, 10],
        index=1
    )

    st.caption(
        "Your interview answers will be sent to Gemini "
        "for evaluation. Avoid sensitive information."
    )

    if st.button("Start Mock Interview"):

        if not job_title.strip():

            st.warning("Please enter a target role.")

        else:

            with st.spinner("Preparing interview questions..."):

                try:

                    questions = generate_interview_questions(
                        job_title,
                        difficulty=difficulty,
                        number_of_questions=number
                    )

                    st.session_state["interview_questions"] = questions
                    st.session_state["question_index"] = 0
                    st.session_state["interview_feedback"] = []
                    st.session_state["interview_role"] = job_title

                except Exception as e:

                    st.error(f"Unable to start interview: {e}")

    questions = st.session_state.get(
        "interview_questions", []
    )

    index = st.session_state.get("question_index", 0)

    if questions and index < len(questions):

        st.divider()

        st.caption(
            f"Interview Role: "
            f"{st.session_state['interview_role']}"
        )

        st.progress(index / len(questions))

        st.subheader(
            f"Question {index + 1} of {len(questions)}"
        )

        question = questions[index]

        st.info(question)

        answer = st.text_area(
            "Your Answer",
            height=200,
            key=f"answer_{index}"
        )

        if st.button("Submit Answer"):

            if answer.strip():

                with st.spinner("Evaluating your answer..."):

                    try:

                        feedback = evaluate_answer(
                            question,
                            answer,
                            st.session_state["interview_role"]
                        )

                        st.session_state["interview_feedback"].append({
                            "question": question,
                            "answer": answer,
                            "feedback": feedback
                        })

                        st.session_state["question_index"] += 1

                        st.rerun()

                    except Exception as e:

                        st.error(f"Evaluation failed: {e}")

            else:

                st.warning("Please enter your answer.")

    feedback_list = st.session_state.get(
        "interview_feedback", []
    )

    if feedback_list:

        st.divider()
        st.header("📊 Interview Feedback")

        for i, item in enumerate(feedback_list):

            with st.expander(
                f"Question {i + 1} - Feedback"
            ):

                st.write("Question:", item["question"])
                st.write("Your Answer:", item["answer"])
                st.markdown(item["feedback"])

    if questions and index >= len(questions):

        st.balloons()

        st.success("Mock interview completed successfully!")

        st.metric(
            "Questions Completed",
            f"{index}/{len(questions)}"
        )

        report = "\n\n".join(
            f"Question: {item['question']}\n\n"
            f"Answer: {item['answer']}\n\n"
            f"Feedback: {item['feedback']}"
            for item in feedback_list
        )

        st.download_button(
            "Download Interview Report",
            data=report,
            file_name="interview_report.md",
            mime="text/markdown"
        )



# ==============================
# RESUME & COVER LETTER
# ==============================

elif page == "Resume & Cover Letter":

    st.title("📝 AI Resume & Cover Letter Generator")

    st.write(
        "Customize your resume and cover letter "
        "for your target internship."
    )

    resume_text = st.session_state.get("resume_text", "")
    internships = st.session_state.get("internships", [])

    if not resume_text:

        st.warning("Please upload and extract your resume first.")

    elif not internships:

        st.warning("Please search for internships first.")

    else:

        selected_index = st.selectbox(
            "Select your target internship",
            range(len(internships)),
            format_func=lambda i: (
                f"{internships[i]['title']} - "
                f"{internships[i]['company'].title()}"
            ),
            key="career_writer_job"
        )

        selected_job = internships[selected_index]

        job_title = selected_job["title"]
        company = selected_job["company"]
        description = selected_job.get("description", "")

        st.subheader(job_title)
        st.write("Company:", company.title())
        st.write("Location:", selected_job["location"])

        with st.expander("View Job Description"):
            st.write(description or "Description unavailable.")

        st.info(
            "Your resume and selected job description "
            "will be sent to Gemini for AI processing."
        )

        consent = st.checkbox(
            "I agree to AI processing of my resume.",
            key="career_writer_consent"
        )

        context = {
            "resume": resume_text,
            "job": selected_job
        }

        tab1, tab2 = st.tabs([
            "Resume Optimization",
            "Cover Letter Generator"
        ])

        # Resume Optimization
        with tab1:

            st.subheader("🎯 Optimize Your Resume")

            if st.button(
                "Generate Optimized Resume",
                disabled=not consent or not description
            ):

                with st.spinner("Optimizing your resume..."):

                    try:

                        optimized = optimize_resume(
                            resume_text,
                            job_title,
                            description
                        )

                        st.session_state["optimized_resume"] = optimized
                        st.session_state["optimized_context"] = context

                        st.success("Optimized resume generated!")

                    except Exception:
                        st.error("Resume optimization failed.")

            if (
                st.session_state.get("optimized_resume")
                and st.session_state.get("optimized_context") == context
            ):

                st.markdown(
                    st.session_state["optimized_resume"]
                )

                st.download_button(
                    "Download Optimized Resume",
                    data=st.session_state["optimized_resume"],
                    file_name="optimized_resume.md",
                    mime="text/markdown"
                )

        # Cover Letter Generator
        with tab2:

            st.subheader("✉️ Personalized Cover Letter")

            if st.button(
                "Generate Cover Letter",
                disabled=not consent or not description
            ):

                with st.spinner("Writing your cover letter..."):

                    try:

                        letter = generate_cover_letter(
                            resume_text,
                            job_title,
                            company,
                            description
                        )

                        st.session_state["cover_letter"] = letter
                        st.session_state["letter_context"] = context

                        st.success("Cover letter generated!")

                    except Exception:
                        st.error("Cover letter generation failed.")

            if (
                st.session_state.get("cover_letter")
                and st.session_state.get("letter_context") == context
            ):

                st.markdown(
                    st.session_state["cover_letter"]
                )

                st.download_button(
                    "Download Cover Letter",
                    data=st.session_state["cover_letter"],
                    file_name="cover_letter.txt",
                    mime="text/plain"
                )

        st.caption(
            "Review all AI-generated content for accuracy "
            "before submitting it to an employer."
        )

        if selected_job.get("apply_url"):

            st.link_button(
                "Visit Official Application Page",
                selected_job["apply_url"]
            )

# ==============================
# APPLICATION TRACKER
# ==============================

elif page == "Application Tracker":

    st.title("📋 Application Tracker")
    if CLOUD_MODE:
        st.info(
            "Cloud demo mode: Your application records "
            "are private to this session and may disappear "
            "when you refresh or close the website."
        )
    st.write(
        "Save internships and manage your "
        "application journey."
    )

    internships = st.session_state.get("internships", [])

    st.subheader("🔖 Save an Internship")

    if internships:

        selected_index = st.selectbox(
            "Choose an internship to save",
            range(len(internships)),
            format_func=lambda i: (
                f"{internships[i]['title']} - "
                f"{internships[i]['company'].title()}"
            ),
            key="tracker_job"
        )

        selected_job = internships[selected_index]

        if st.button(
            "Save Internship",
            disabled=not selected_job.get("apply_url")
        ):

            added = add_application(
                selected_job["company"].title(),
                selected_job["title"],
                selected_job.get("location"),
                selected_job["apply_url"]
            )

            if added:
                st.success("Internship saved successfully!")

            else:
                st.warning("Internship is already saved.")

    else:

        st.info(
            "Search internships in the Internship "
            "Hunter section to save opportunities."
        )

    st.divider()

    applications = get_applications()

    # Application statistics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Applications",
        len(applications)
    )

    col2.metric(
        "Applied",
        sum(a["status"] == "Applied"
            for a in applications)
    )

    col3.metric(
        "Interviews",
        sum(a["status"] == "Interview"
            for a in applications)
    )

    col4.metric(
        "Selected",
        sum(a["status"] == "Selected"
            for a in applications)
    )

    st.divider()

    st.header("📊 Application History")

    statuses = [
        "Saved",
        "Applied",
        "Shortlisted",
        "Interview",
        "Selected",
        "Rejected"
    ]

    status_filter = st.selectbox(
        "Filter by status",
        ["All"] + statuses
    )

    filtered = [
        app for app in applications
        if status_filter == "All"
        or app["status"] == status_filter
    ]

    if not filtered:

        st.info("No applications found.")

    for application in filtered:

        app_id = application["id"]

        with st.container(border=True):

            st.subheader(application["job_title"])

            st.write("🏢 Company:", application["company"])
            st.write("📍 Location:", application["location"])
            st.write("Current Status:", application["status"])

            if application["applied_date"]:
                st.caption(
                    f"Applied Date: "
                    f"{application['applied_date']}"
                )

            current_status = application["status"]

            new_status = st.selectbox(
                "Update Status",
                statuses,
                index=(
                    statuses.index(current_status)
                    if current_status in statuses
                    else 0
                ),
                key=f"status_{app_id}"
            )

            notes = st.text_area(
                "Application Notes",
                value=application["notes"] or "",
                key=f"notes_{app_id}"
            )

            left, middle, right = st.columns(3)

            with left:

                if st.button(
                    "Update",
                    key=f"update_{app_id}"
                ):

                    update_application(
                        app_id,
                        new_status,
                        notes
                    )

                    st.rerun()

            with middle:

                st.link_button(
                    "View Internship",
                    application["apply_url"]
                )

            with right:

                confirm_delete = st.checkbox(
                    "Confirm deletion",
                    key=f"confirm_{app_id}"
                )

                if st.button(
                    "Delete",
                    key=f"delete_{app_id}",
                    disabled=not confirm_delete
                ):

                    delete_application(app_id)

                    st.rerun()



# ==============================
# GITHUB INTELLIGENCE
# ==============================

elif page == "GitHub Intelligence":

    st.title("💻 GitHub Portfolio Intelligence")

    st.write(
        "Analyze your GitHub portfolio and discover "
        "ways to improve your internship readiness."
    )

    username = st.text_input(
        "Enter GitHub Username",
        placeholder="Your GitHub username"
    )

    target_role = st.text_input(
        "Target Internship Role",
        value="AI/ML Intern"
    )

    st.caption(
        "Public repository metadata will be retrieved "
        "from GitHub and sent to Gemini for analysis."
    )

    if st.button("Analyze GitHub Portfolio"):

        if not username.strip() or not target_role.strip():

            st.warning(
                "Please enter your username and target role."
            )

        else:

            with st.spinner("Analyzing GitHub portfolio..."):

                try:

                    result = analyze_github(
                        username.strip(),
                        target_role.strip()
                    )

                    st.session_state["github_result"] = result
                    st.session_state["github_context"] = (
                        username.strip(),
                        target_role.strip()
                    )

                    st.success("Portfolio analysis completed!")

                except Exception as e:

                    st.error(f"GitHub analysis failed: {e}")

    result = st.session_state.get("github_result")

    if (
        result
        and st.session_state.get("github_context")
        == (username.strip(), target_role.strip())
    ):

        projects = result.get("projects", [])
        languages = result.get("languages", {})

        st.divider()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Repositories",
            result["total_repositories"]
        )

        col2.metric(
            "Languages",
            len(languages)
        )

        col3.metric(
            "Total Stars",
            sum(p["stars"] for p in projects)
        )

        col4.metric(
            "Non-Fork Repositories",
            sum(not p["is_fork"] for p in projects)
        )

        if languages:

            st.subheader("📊 Primary Language Distribution")

            st.bar_chart(languages)

        st.divider()

        tab1, tab2 = st.tabs([
            "AI Portfolio Analysis",
            "Public Repositories"
        ])

        with tab1:

            st.markdown(result["analysis"])

            st.download_button(
                "Download Portfolio Report",
                data=result["analysis"],
                file_name="github_portfolio_report.md",
                mime="text/markdown"
            )

        with tab2:

            for project in projects:

                with st.container(border=True):

                    st.subheader(project["name"])

                    st.write(
                        project["description"]
                        or "No description available."
                    )

                    st.write(
                        "Language:",
                        project["language"] or "Not classified"
                    )

                    st.write("⭐ Stars:", project["stars"])

                    st.write("Forked:", project["is_fork"])

                    st.link_button(
                        "View Repository",
                        project["url"]
                    )

        st.caption(
            "This analysis is based on public repository "
            "metadata, not source-code inspection."
        )

# ==============================
# SCAM RISK DETECTOR
# ==============================

elif page == "Scam Risk Detector":

    st.title("🛡️ AI Internship Scam Risk Detector")

    st.write(
        "Analyze suspicious internship offers "
        "and identify potential fraud warning signs."
    )

    job_text = st.text_area(
        "Paste Internship Offer or Job Description",
        height=250,
        placeholder=(
            "Paste a suspicious internship offer here..."
        )
    )

    st.info(
        "Remove personal information, passwords, "
        "OTP codes and banking details before analysis."
    )

    consent = st.checkbox(
        "I agree to send this text to Gemini for analysis.",
        key="scam_consent"
    )

    if st.button(
        "Analyze Internship Risk",
        disabled=not consent
    ):

        if not job_text.strip():

            st.warning(
                "Please enter an internship offer."
            )

        else:

            with st.spinner("Analyzing potential risks..."):

                try:

                    result = detect_scam_risk(job_text)

                    st.session_state["scam_result"] = result
                    st.session_state["scam_text"] = job_text

                    st.success("Risk analysis completed!")

                except Exception:

                    st.error(
                        "Analysis failed. Please try again."
                    )

    result = st.session_state.get("scam_result")

    if (
        result
        and st.session_state.get("scam_text") == job_text
    ):

        score = result["risk_score"]
        level = result["risk_level"]

        st.divider()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Risk Score",
            f"{score}/100"
        )

        col2.metric(
            "Risk Level",
            level
        )

        col3.metric(
            "Warning Signs",
            len(result["warning_signs"])
        )

        st.progress(score / 100)

        if level == "High":

            st.error(
                "High Risk: Multiple warning signs detected. "
                "Verify independently before proceeding."
            )

        elif level == "Medium":

            st.warning(
                "Medium Risk: Exercise caution and "
                "verify the employer."
            )

        else:

            st.info(
                "Low keyword-based risk does not "
                "guarantee a legitimate internship."
            )

        st.subheader("⚠️ Detected Warning Signs")

        if result["warning_signs"]:

            for warning in result["warning_signs"]:

                st.write(f"⚠️ {warning.title()}")

        else:

            st.write("No predefined warning phrases detected.")

        st.divider()

        st.subheader("🤖 AI Risk Assessment Report")

        st.markdown(result["analysis"])

        st.download_button(
            "Download Risk Assessment Report",
            data=(
                f"Risk Score: {score}/100\n"
                f"Risk Level: {level}\n\n"
                + result["analysis"]
            ),
            file_name="internship_risk_report.md",
            mime="text/markdown"
        )

        st.caption(
            "This assessment is based on heuristic rules "
            "and AI analysis. It does not prove fraud "
            "or guarantee employer legitimacy."
        )





# ==============================
# AI CAREER ASSISTANT
# ==============================


elif page == "AI Career Assistant":


    st.title("🤖 AI Career Assistant")

    question = st.text_area(
        "Ask your career-related question"
    )

    if st.button("Get AI Guidance"):

        if question.strip():

            with st.spinner("AI is thinking..."):

                try:

                    prompt = (
                        "Act as a professional career mentor "
                        "for engineering students. "
                        + question
                    )

                    response = generate_response(prompt)

                    st.markdown(response)

                except Exception:
                    st.error("Unable to generate AI response.")

        else:
            st.warning("Please enter a question.")


# ==============================
# UPCOMING MODULES
# ==============================

else:

    st.title(page)
    st.info("This module is under development.")


# Sidebar footer
st.sidebar.divider()
st.sidebar.caption("Version 1.0 | Internship Hunter AI")
