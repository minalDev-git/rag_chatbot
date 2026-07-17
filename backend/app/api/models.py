from pydantic import BaseModel
from typing import List


class ChatRequest(BaseModel):
    question: str

class Result(BaseModel):
    chunking: str
    retrieval: str
    answer: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int

class ChatResponse(BaseModel):
    question: str
    results: List[Result]