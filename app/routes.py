from fastapi import APIRouter, HTTPException
from app.schemas import ChatRequest, ChatResponse
from app.tavily_client import search_web
from app.prompt_builder import build_messages
from app.ollama_client import generate_with_ollama
from app.config import OLLAMA_MODEL

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    debug_steps = []
    user_message = payload.message.strip()

    debug_steps.append({
        "step": "received_message",
        "details": user_message
    })

    sources = []
    use_web_search = getattr(payload, "use_web_search", True)
    if use_web_search:
        debug_steps.append({
            "step": "tavily_search_started",
            "details": user_message
        })
        try:
            sources = search_web(user_message)
            debug_steps.append({
                "step": "tavily_search_completed",
                "details": f"{len(sources)} results fetched"
            })
        except Exception as e:
            debug_steps.append({
                "step": "tavily_search_failed",
                "details": str(e)
            })

    messages = build_messages(user_message, sources)

    debug_steps.append({
        "step": "prompt_built",
        "details": f"{len(messages)} messages sent to Ollama"
    })

    try:
        answer = generate_with_ollama(messages)
        debug_steps.append({
            "step": "ollama_response_received",
            "details": f"model={OLLAMA_MODEL}"
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ollama call failed: {str(e)}")

    return {
        "answer": answer,
        "backend_type": "llm_based",
        "debug": {
            "model": OLLAMA_MODEL,
            "sources": sources,
            "messages": messages,
            "steps": debug_steps
        }
    }