import uvicorn
from fastapi import FastAPI
from app.routers import chat  # 我们现在只专注于把 chat 路由跑通

app = FastAPI(
    title="FastAPI LLM Service",
    description="统一大模型 API 后端",
    version="1.0.0"
)

# 注册路由：把 /v1/chat 挂载上去
app.include_router(chat.router)

@app.get("/")
async def root():
    return {"status": "healthy", "message": "FastAPI LLM Service is running"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)