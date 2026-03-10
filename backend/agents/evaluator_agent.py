import json
import re
from langchain_ollama import ChatOllama
from config import LLM_MODEL, OLLAMA_BASE_URL
from models.schemas import Question, AnswerEvaluation

EVALUATE_PROMPT = """请评估候选人对以下面试题的回答。

题目：{question}
考察意图：{intent}
参考答案要点：{reference_points}
候选人回答：{answer}

只输出JSON，不要有其他文字，不要有markdown代码块标记：
{{
  "score": 7,
  "strengths": ["回答中的亮点"],
  "weaknesses": ["不足之处"],
  "missing_points": ["遗漏的关键点"],
  "should_follow_up": false,
  "follow_up_direction": "如需追问的方向"
}}

评分标准：
- 9-10分：回答完整、准确、有深度、有个人见解
- 7-8分：基本正确，覆盖了主要知识点
- 5-6分：部分正确，有明显遗漏
- 3-4分：回答方向对但内容较浅或有错误
- 1-2分：基本答不上来或严重错误"""


def _extract_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r'^```(?:json)?\s*', '', text)
    text = re.sub(r'\s*```$', '', text)
    return json.loads(text)


async def evaluate_answer(question: Question, answer: str) -> AnswerEvaluation:
    llm = ChatOllama(base_url=OLLAMA_BASE_URL, model=LLM_MODEL, temperature=0)
    prompt = EVALUATE_PROMPT.format(
        question=question.content,
        intent=question.intent,
        reference_points=", ".join(question.reference_points),
        answer=answer,
    )

    for _ in range(2):
        try:
            response = await llm.ainvoke(prompt)
            data = _extract_json(response.content)
            return AnswerEvaluation(
                question_id=question.id,
                question=question.content,
                answer=answer,
                score=data.get("score", 5),
                strengths=data.get("strengths", []),
                weaknesses=data.get("weaknesses", []),
                missing_points=data.get("missing_points", []),
                should_follow_up=data.get("should_follow_up", False),
                follow_up_direction=data.get("follow_up_direction", ""),
            )
        except Exception as e:
            print(f"评估失败: {e}")
            continue

    return AnswerEvaluation(
        question_id=question.id,
        question=question.content,
        answer=answer,
        score=5,
    )
