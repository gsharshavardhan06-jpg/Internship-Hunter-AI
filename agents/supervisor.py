
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from agents.resume_agent import analyze_resume
from agents.matching_agent import match_resume_to_job
from agents.skill_gap_agent import analyze_skill_gap


# Shared State
class CareerState(TypedDict, total=False):

    resume_text: str
    job_title: str
    job_description: str
    resume_analysis: str
    match_result: dict
    skill_roadmap: str
    interview_questions: str


# Node 1: Resume Analysis
def resume_node(state: CareerState):

    analysis = analyze_resume(
        state["resume_text"]
    )

    return {"resume_analysis": analysis}


# Node 2: Internship Matching
def matching_node(state: CareerState):

    result = match_resume_to_job(
        state["resume_text"],
        state["job_description"]
    )

    return {"match_result": result}


# Node 3: Skill Gap Analysis
def skill_gap_node(state: CareerState):

    roadmap = analyze_skill_gap(
        state["match_result"],
        state["job_title"]
    )

    return {"skill_roadmap": roadmap}


# Conditional Routing
def decide_next_step(state: CareerState):

    result = state["match_result"]

    if result["match_score"] is None:
        return "skip"

    if result["missing_skills"]:
        return "skill_gap"

    return "skip"


# Node 4: Skip Roadmap
def skip_roadmap_node(state: CareerState):

    if state["match_result"]["match_score"] is None:

        message = "Insufficient job requirements."

    else:

        message = (
            "All extracted required skills are matched. "
            "Focus on interview preparation."
        )

    return {"skill_roadmap": message}


# Create Graph
workflow = StateGraph(CareerState)


# Add Nodes
workflow.add_node("resume", resume_node)
workflow.add_node("matching", matching_node)
workflow.add_node("skill_gap", skill_gap_node)
workflow.add_node("skip_roadmap", skip_roadmap_node)


# Add Normal Edges
workflow.add_edge(START, "resume")
workflow.add_edge("resume", "matching")


# Add Conditional Edges
workflow.add_conditional_edges(
    "matching",
    decide_next_step,
    {
        "skill_gap": "skill_gap",
        "skip": "skip_roadmap"
    }
)


# End Connections
workflow.add_edge("skill_gap", END)
workflow.add_edge("skip_roadmap", END)


# Compile Graph
career_graph = workflow.compile()
