
from agents.supervisor import career_graph

# Initial State
initial_state = {

    "resume_text": (
        "Second-year AIML engineering student. "
        "Skills: Python, SQL, Git and Machine Learning. "
        "Projects: RAG chatbot and Internship Hunter AI."
    ),

    "job_title": "AI Engineering Intern",

    "job_description": (
        "Required skills: Python, SQL, Machine Learning, "
        "Docker and FastAPI."
    )
}

# Execute LangGraph workflow
print("Starting AI Career Intelligence Workflow...")

result = career_graph.invoke(initial_state)

# Display Resume Analysis
print("\n===== RESUME ANALYSIS =====\n")

print(result["resume_analysis"])

# Display Internship Matching
print("\n===== MATCH RESULT =====\n")

print(result["match_result"])

# Display Learning Roadmap
print("\n===== SKILL DEVELOPMENT ROADMAP =====\n")

print(result["skill_roadmap"])

print("\nWorkflow completed successfully!")