"""面试准备阶段 LangGraph 工作流"""
import uuid
from typing import TypedDict
from langgraph.graph import StateGraph, END
from models.schemas import ResumeData, JDData, MatchAnalysis, Question
from agents.resume_agent import parse_resume
from agents.jd_agent import process_jd
from agents.match_agent import analyze_match
from agents.question_agent import generate_questions


class SetupState(TypedDict):
    resume_text: str
    position_title: str
    company: str
    jd_text: str
    resume: ResumeData | None
    jd: JDData | None
    match_analysis: MatchAnalysis | None
    questions: list[Question]
    interview_id: str


async def node_parse_resume(state: SetupState) -> SetupState:
    resume = await parse_resume(state["resume_text"])
    return {**state, "resume": resume}


async def node_process_jd(state: SetupState) -> SetupState:
    jd = await process_jd(
        position_title=state["position_title"],
        company=state["company"],
        jd_text=state["jd_text"],
    )
    return {**state, "jd": jd}


async def node_analyze_match(state: SetupState) -> SetupState:
    match = await analyze_match(state["resume"], state["jd"])
    return {**state, "match_analysis": match}


async def node_generate_questions(state: SetupState) -> SetupState:
    questions = await generate_questions(
        resume=state["resume"],
        jd=state["jd"],
        match=state["match_analysis"],
    )
    interview_id = str(uuid.uuid4())
    return {**state, "questions": questions, "interview_id": interview_id}


def build_setup_graph():
    graph = StateGraph(SetupState)
    graph.add_node("parse_resume", node_parse_resume)
    graph.add_node("process_jd", node_process_jd)
    graph.add_node("analyze_match", node_analyze_match)
    graph.add_node("generate_questions", node_generate_questions)

    graph.set_entry_point("parse_resume")
    graph.add_edge("parse_resume", "process_jd")
    graph.add_edge("process_jd", "analyze_match")
    graph.add_edge("analyze_match", "generate_questions")
    graph.add_edge("generate_questions", END)

    return graph.compile()


setup_graph = build_setup_graph()


async def run_setup(
    resume_text: str,
    position_title: str,
    company: str = "",
    jd_text: str = "",
) -> SetupState:
    initial_state: SetupState = {
        "resume_text": resume_text,
        "position_title": position_title,
        "company": company,
        "jd_text": jd_text,
        "resume": None,
        "jd": None,
        "match_analysis": None,
        "questions": [],
        "interview_id": "",
    }
    result = await setup_graph.ainvoke(initial_state)
    return result
