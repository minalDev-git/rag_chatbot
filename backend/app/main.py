from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from fastapi import APIRouter
from app.api.chat import execute_rag_combination
from app.api.models import ChatRequest, ChatResponse

load_dotenv()
url = os.getenv("FRONTEND_URL")

app = FastAPI()

origins = [url]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, # type: ignore
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

router = APIRouter()


@app.get("/")
def root():
    return {"message": "FastAPI is running!"}

@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Chat endpoint that processes a question through all 6 RAG combinations:
    - 3 Chunking strategies: recursive, semantic, hierarchical
    - 2 Retrieval methods: similarity, mmr
    """
    question = request.question
    
    chunking_strategies = ["recursive", "semantic", "hierarchical"]
    retrieval_methods = ["similarity", "mmr"]
    
    results = []
    # Execute all 6 combinations
    for chunking in chunking_strategies:
        for retrieval in retrieval_methods:
            result = execute_rag_combination(question, chunking, retrieval)
            if result:
                results.append(result)
    
    # Return response with all results
    response = ChatResponse(
        question=question,
        results=results
    )
    
    return response


