import json
import re
from datetime import datetime
from langchain_ollama import ChatOllama
from config import LLM_MODEL, OLLAMA_BASE_URL
from models.schemas import InterviewReport, DimensionScores, QuestionReview

REPORT_PROMPT = """你是面试评估专家。请根据以下面试数据生成完整的面试复盘报告。

目标岗位：{position_title}
面试时长：{duration}分钟
各题评估数据：
{evaluations_json}

只输出JSON，不要有其他文字，不要有markdown代码块标记：
{{
  "overall_score": 75,
  "dimension_scores": {{
    "technical_depth": 70,
    "expression_clarity": 80,
    "project_understanding": 75,
    "problem_solving": 65,
    "communication": 85
  }},
  "question_reviews": [
    {{
      "question_id": "q1",
      "question": "题目内容",
      "user_answer": "用户回答摘要",
      "score": 7,
      "strengths": ["亮点"],
      "weaknesses": ["不足"],
      "reference_answer": "参考答案要点",
      "suggestion": "改进建议"
    }}
  ],
  "overall_suggestions": ["总体改进建议1", "总体改进建议2"],
  "study_plan": ["推荐学习方向1", "推荐学习方向2"]
}}"""


def _extract_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r'^```(?:json)?\s*', '', text)
    text = re.sub(r'\s*```$', '', text)
    return json.loads(text)


async def generate_report(session: dict) -> InterviewReport:
    jd = session["jd"]
    evaluations = session.get("evaluations", [])
    start_time = session.get("start_time", 0)
    end_time = session.get("end_time", start_time)
    duration_sec = int(end_time - start_time)
    duration_min = max(1, duration_sec // 60)

    # 构建评估摘要
    eval_summary = []
    for ev in evaluations:
        eval_summary.append({
            "question_id": ev.question_id,
            "question": ev.question,
            "answer": ev.answer[:300],
            "score": ev.score,
            "strengths": ev.strengths,
            "weaknesses": ev.weaknesses,
            "missing_points": ev.missing_points,
        })

    if not eval_summary:
        # 没有评估数据时生成最小报告
        return _minimal_report(session, duration_sec)

    llm = ChatOllama(base_url=OLLAMA_BASE_URL, model=LLM_MODEL, temperature=0)
    prompt = REPORT_PROMPT.format(
        position_title=jd.title,
        duration=duration_min,
        evaluations_json=json.dumps(eval_summary, ensure_ascii=False, indent=2),
    )

    for _ in range(2):
        try:
            response = await llm.ainvoke(prompt)
            data = _extract_json(response.content)

            reviews = []
            for r in data.get("question_reviews", []):
                reviews.append(QuestionReview(
                    question_id=r.get("question_id", ""),
                    question=r.get("question", ""),
                    user_answer=r.get("user_answer", ""),
                    score=r.get("score", 5),
                    strengths=r.get("strengths", []),
                    weaknesses=r.get("weaknesses", []),
                    reference_answer=r.get("reference_answer", ""),
                    suggestion=r.get("suggestion", ""),
                ))

            ds = data.get("dimension_scores", {})
            return InterviewReport(
                interview_id=session["id"],
                date=datetime.now().strftime("%Y-%m-%d %H:%M"),
                duration=duration_sec,
                target_position=jd.title,
                overall_score=data.get("overall_score", 60),
                dimension_scores=DimensionScores(
                    technical_depth=ds.get("technical_depth", 60),
                    expression_clarity=ds.get("expression_clarity", 60),
                    project_understanding=ds.get("project_understanding", 60),
                    problem_solving=ds.get("problem_solving", 60),
                    communication=ds.get("communication", 60),
                ),
                question_reviews=reviews,
                overall_suggestions=data.get("overall_suggestions", []),
                study_plan=data.get("study_plan", []),
            )
        except Exception as e:
            print(f"报告生成失败: {e}")
            continue

    return _minimal_report(session, duration_sec)


def _minimal_report(session: dict, duration_sec: int) -> InterviewReport:
    jd = session.get("jd")
    evaluations = session.get("evaluations", [])
    avg_score = int(sum(e.score for e in evaluations) / len(evaluations) * 10) if evaluations else 60
    reviews = [
        QuestionReview(
            question_id=e.question_id,
            question=e.question,
            user_answer=e.answer[:200],
            score=e.score,
            strengths=e.strengths,
            weaknesses=e.weaknesses,
            reference_answer="请参考相关文档",
            suggestion="继续加强该方向的学习",
        )
        for e in evaluations
    ]
    return InterviewReport(
        interview_id=session["id"],
        date=datetime.now().strftime("%Y-%m-%d %H:%M"),
        duration=duration_sec,
        target_position=jd.title if jd else "未知岗位",
        overall_score=avg_score,
        question_reviews=reviews,
        overall_suggestions=["建议多练习技术深度题", "提升项目讲解的结构性"],
        study_plan=["深入学习核心技术栈", "多做实战项目"],
    )
