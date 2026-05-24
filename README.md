# FastAPI LLM Service

一个极简的 FastAPI 后端服务，抽象了多种大模型 API（智谱 AI / OpenAI 兼容），提供统一的 RESTful 接口。

> 简历项目利器 —— 展示后端架构设计 + LLM 集成能力

---

## 项目结构

```
fastapi-llm-service/
├── app/
│   ├── main.py              # FastAPI 入口
│   ├── config.py            # 配置管理（环境变量 + .env）
│   ├── models/
│   │   └── schemas.py       # Pydantic 请求/响应模型
│   ├── providers/
│   │   ├── base.py          # Provider 抽象基类
│   │   ├── zhipu.py         # 智谱 AI (GLM) 实现
│   │   └── openai_compat.py # OpenAI 兼容接口实现
│   └── routers/
│       ├── chat.py          # POST /v1/chat   多轮对话
│       ├── generate.py      # POST /v1/generate 文本生成
│       └── models.py        # GET  /v1/models  模型列表
├── .env.example
├── .gitignore
└── requirements.txt
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置密钥

```bash
cp .env.example .env
# 编辑 .env，填入你的 API Key
```

至少配置一个 Provider：

| Provider | 环境变量 | 获取地址 |
|----------|---------|---------|
| 智谱 AI  | `ZHIPU_API_KEY` | https://open.bigmodel.cn |
| OpenAI   | `OPENAI_API_KEY` | https://platform.openai.com |

### 3. 启动服务

```bash
uvicorn app.main:app --reload
```

访问 **http://localhost:8000/docs** 即可在 Swagger UI 中测试所有接口。

## API 一览

| 方法 | 路径 | 说明 |
|------|------|------|
| GET  | `/` | 健康检查 |
| GET  | `/docs` | Swagger UI 交互文档 |
| POST | `/v1/chat` | 多轮对话 |
| POST | `/v1/generate` | 单次文本生成 |
| GET  | `/v1/models` | 查看所有可用模型 |

### 调用示例

```bash
# 聊天
curl -X POST http://localhost:8000/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{"role": "user", "content": "你好！"}],
    "provider": "zhipu"
  }'

# 文本生成
curl -X POST http://localhost:8000/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "用一句话总结 FastAPI",
    "provider": "openai"
  }'

# 模型列表
curl http://localhost:8000/v1/models
```

## 设计亮点

- **Provider 抽象层** —— 新增模型只需继承 `BaseProvider`，注册到 `providers/__init__.py`
- **统一数据模型** —— 不同后端的请求/响应格式归一化
- **开箱即用** —— Swagger UI 自动生成，无需前端

## 扩展新 Provider

1. 在 `app/providers/` 下新建文件，继承 `BaseProvider`
2. 实现 `chat()`、`generate()`、`available_models()` 三个方法
3. 在 `providers/__init__.py` 的 `registry` 字典中注册
4. 在 `.env` 中添加对应密钥

---

MIT License
