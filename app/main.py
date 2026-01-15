from fastapi import FastAPI
from app.rag_graph import build_graph
from app.schemas import ChatRequest, ChatResponse

app = FastAPI(title="Agentic AI RAG Chatbot")

rag_app = build_graph()

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    result = rag_app.invoke({"question": request.question})
    return ChatResponse(
        answer=result["answer"],
        contexts=result.get("contexts", []),
        confidence=result["confidence"]
    )
