import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# 注意：这里设置了 prefix="/v1"，所以最终网页上的接口路径是 /v1/chat
router = APIRouter(prefix="/v1", tags=["Chat"])

# 初始化客户端，直接指向 DeepSeek 官方标准 V1 路径
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://api.deepseek.com/v1"
)

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[Message]
    model: str = "deepseek-chat"
    temperature: float = 0.7
    max_tokens: int = 1000

@router.post("/chat", summary="Chat Endpoint")
async def chat_endpoint(request: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=502, detail="服务器未配置 OPENAI_API_KEY")

    try:
        formatted_messages = [{"role": m.role, "content": m.content} for m in request.messages]
        
        response = client.chat.completions.create(
            model=request.model,
            messages=formatted_messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        ai_reply = response.choices[0].message.content
        return {
            "code": 200,
            "reply": ai_reply,
            "usage": dict(response.usage)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"大模型请求失败: {str(e)}")