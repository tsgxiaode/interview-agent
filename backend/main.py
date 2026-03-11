import os
from dotenv import load_dotenv
load_dotenv()  # 加载 .env 文件中的环境变量

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 确保上传和向量库目录存在
os.makedirs("./uploads", exist_ok=True)
os.makedirs("./vectorstore", exist_ok=True)

app = FastAPI(title="InterviewAgent API", version="1.0.0")

# CORS配置，允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 面试会话状态（内存存储）
interview_sessions: dict[str, dict] = {}

# 注册路由
from routers import resume, interview, report
app.include_router(resume.router, prefix="/api/resume", tags=["resume"])
app.include_router(interview.router, prefix="/api/interview", tags=["interview"])
app.include_router(report.router, prefix="/api/report", tags=["report"])


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "message": "InterviewAgent API is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
