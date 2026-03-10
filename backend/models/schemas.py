from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


# ========== 简历相关 ==========
class Education(BaseModel):
    school: str
    degree: str
    major: str
    duration: str = ""


class WorkExperience(BaseModel):
    company: str
    role: str
    duration: str
    description: str


class Project(BaseModel):
    name: str
    role: str
    tech_stack: list[str]
    description: str
    highlights: list[str]


class ResumeData(BaseModel):
    name: str = ""
    education: list[Education] = []
    skills: list[str] = []
    work_experience: list[WorkExperience] = []
    projects: list[Project] = []
    strengths: list[str] = []
    raw_text: str = ""


# ========== 岗位相关 ==========
class JDSource(str, Enum):
    USER_INPUT = "user_input"
    AUTO_GENERATED = "auto_generated"


class JDData(BaseModel):
    title: str
    company: str = ""
    source: JDSource = JDSource.AUTO_GENERATED
    raw_text: str = ""
    requirements_must: list[str] = []
    requirements_plus: list[str] = []
    responsibilities: list[str] = []
    keywords: list[str] = []


# ========== 匹配分析 ==========
class MatchAnalysis(BaseModel):
    matched_skills: list[str] = []
    missing_skills: list[str] = []
    strong_points: list[str] = []
    weak_points: list[str] = []
    interview_focus: list[str] = []


# ========== 面试题目 ==========
class InterviewPhase(str, Enum):
    OPENING = "opening"
    TECHNICAL = "technical"
    PROJECT = "project"
    SCENARIO = "scenario"
    OPEN = "open"


class Question(BaseModel):
    id: str
    phase: InterviewPhase
    content: str
    intent: str = ""
    follow_ups: list[str] = []
    reference_points: list[str] = []


# ========== 面试对话 ==========
class ChatMessage(BaseModel):
    role: str  # "interviewer" | "candidate"
    content: str
    phase: InterviewPhase = InterviewPhase.OPENING
    question_id: str = ""
    timestamp: float = 0


# ========== 评估 ==========
class AnswerEvaluation(BaseModel):
    question_id: str
    question: str
    answer: str
    score: int = 0
    strengths: list[str] = []
    weaknesses: list[str] = []
    missing_points: list[str] = []
    should_follow_up: bool = False
    follow_up_direction: str = ""


# ========== 面试报告 ==========
class DimensionScores(BaseModel):
    technical_depth: int = 0
    expression_clarity: int = 0
    project_understanding: int = 0
    problem_solving: int = 0
    communication: int = 0


class QuestionReview(BaseModel):
    question_id: str
    question: str
    user_answer: str
    score: int
    strengths: list[str]
    weaknesses: list[str]
    reference_answer: str
    suggestion: str


class InterviewReport(BaseModel):
    interview_id: str
    date: str
    duration: int = 0
    target_position: str
    overall_score: int = 0
    dimension_scores: DimensionScores = DimensionScores()
    question_reviews: list[QuestionReview] = []
    overall_suggestions: list[str] = []
    study_plan: list[str] = []


# ========== API请求/响应 ==========
class SetupRequest(BaseModel):
    position_title: str
    company: str = ""
    jd_text: str = ""
    resume_id: str


class SetupResponse(BaseModel):
    interview_id: str
    resume: ResumeData
    jd: JDData
    match_analysis: MatchAnalysis
    question_count: int


class ChatRequest(BaseModel):
    interview_id: str
    message: str


class InterviewStatus(BaseModel):
    interview_id: str
    current_phase: InterviewPhase
    question_index: int
    total_questions: int
    is_complete: bool
