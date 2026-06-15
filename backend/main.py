from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="ITSmart Chatbot API",
    description="소스코드 분석 AI 챗봇 백엔드",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def read_root():
    return {"message": "Hello World! Backend API is running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}