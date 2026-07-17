
from dotenv import load_dotenv
import os
from langchain.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from langchain_core.callbacks.usage import UsageMetadataCallbackHandler
from app.api.models import Result
from app.rag.retrieval_methods import similarity_score_retriever, mmr_retrieval

load_dotenv()

# Initialize LLM
groq_api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7,
)

def get_context_from_docs(docs):
    """Convert retrieved documents to context string"""
    if not docs:
        return "No relevant context found."
    return "\n\n".join([doc.page_content for doc in docs])

def execute_rag_combination(question: str, chunking_strategy: str, retrieval_method: str):
    """Execute RAG pipeline for a specific chunking and retrieval combination"""
    try:

        # Retrieve documents based on the retrieval method
        # Pass the chunking strategy so retrievers can filter by metadata or choose separate stores
        if retrieval_method == "similarity":
            retrieved_docs = similarity_score_retriever(question,chunking_strategy)
        elif retrieval_method == "mmr":
            retrieved_docs = mmr_retrieval(question,chunking_strategy=chunking_strategy)
        else:
            return None

        # Get context from retrieved documents
        context = get_context_from_docs(retrieved_docs)
        print(f"Total context length: {len(context)}")
       
        
        # Create the prompt
        prompt = f"""Answer this question using ONLY the context below.

    Context:
    {context}

    Question: {question}

    Provide your answer in at least two lines (separate lines or short paragraphs), using complete sentences.
    If the answer is not in the context, respond exactly: "I do not have enough information to answer that."
    """

        
        # Invoke LLM with usage metadata callback
        usage_callback = UsageMetadataCallbackHandler()
        response = llm.invoke(
            [SystemMessage(content="You are a helpful assistant"), HumanMessage(content=prompt)],
            config={"callbacks": [usage_callback]},
        )

        # Extract token usage from callback state or response metadata
        usage_metadata = None
        if usage_callback.usage_metadata:
            usage_metadata = next(iter(usage_callback.usage_metadata.values()))
        elif hasattr(response, "usage_metadata") and response.usage_metadata:
            usage_metadata = response.usage_metadata
        elif hasattr(response, "response_metadata"):
            usage_metadata = response.response_metadata.get("usage_metadata") or response.response_metadata.get("usage")

        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0
        if usage_metadata:
            prompt_tokens = usage_metadata.get("input_tokens", usage_metadata.get("prompt_tokens", 0))
            completion_tokens = usage_metadata.get("output_tokens", usage_metadata.get("completion_tokens", 0))
            total_tokens = usage_metadata.get("total_tokens", prompt_tokens + completion_tokens)

        # Handle response content - ensure it's a string
        answer_content = response.content if isinstance(response.content, str) else str(response.content)
        
        result = Result(
            chunking=chunking_strategy,
            retrieval=retrieval_method,
            answer=answer_content,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
        )
        
        return result
    
    except Exception as e:
        print(f"Error in RAG combination ({chunking_strategy}, {retrieval_method}): {str(e)}")
        return None