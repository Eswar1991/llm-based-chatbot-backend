from pydantic import BaseModel
from typing import Any, Dict, List, Optional

class ChatRequest(BaseModel):
    message: str
    use_web_search: bool = True

class SourceItem(BaseModel):
    title: str
    url: str
    content: str

class ChatResponse(BaseModel):
    answer: str
    backend_type: str
    debug: Dict[str, Any]