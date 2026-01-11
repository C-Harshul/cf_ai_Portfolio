"""FastAPI endpoint for RAG query system."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
import sys
import uuid

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.chain import build_rag_chain
from rag.memory import get_session_history, clear_session, delete_session, get_session_count
from ingestion.embeddings import CFWorkersAIEmbeddings, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN, CF_EMBEDDINGS_MODEL
from config.settings import GOOGLE_API_KEY

app = FastAPI(
    title="Portfolio RAG Query API",
    version="1.0.0",
    description="API endpoint for querying the RAG system using LangChain with conversation memory"
)

# Enable CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    """Request model for RAG query."""
    question: str
    session_id: Optional[str] = None
    force_refresh: Optional[bool] = False


class QueryResponse(BaseModel):
    """Response model for RAG query."""
    answer: str
    question: str
    session_id: str
    status: str = "success"


class SessionResponse(BaseModel):
    """Response model for session creation."""
    session_id: str
    message: str


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "Portfolio RAG Query API",
        "active_sessions": get_session_count()
    }


@app.post("/session", response_model=SessionResponse)
def create_session():
    """
    Create a new conversation session.
    
    Returns:
        SessionResponse with a new session_id
    """
    session_id = str(uuid.uuid4())
    # Initialize session history (will be created on first use)
    get_session_history(session_id)
    return SessionResponse(
        session_id=session_id,
        message="Session created successfully"
    )


@app.delete("/session/{session_id}")
def delete_session_endpoint(session_id: str):
    """
    Delete a conversation session.
    
    Args:
        session_id: The session ID to delete
        
    Returns:
        Success message
    """
    deleted = delete_session(session_id)
    if deleted:
        return {"message": f"Session {session_id} deleted successfully"}
    else:
        raise HTTPException(
            status_code=404,
            detail=f"Session {session_id} not found"
        )


@app.post("/session/{session_id}/clear")
def clear_session_endpoint(session_id: str):
    """
    Clear conversation history for a session (keeps session alive).
    
    Args:
        session_id: The session ID to clear
        
    Returns:
        Success message
    """
    cleared = clear_session(session_id)
    if cleared:
        return {"message": f"Session {session_id} history cleared successfully"}
    else:
        raise HTTPException(
            status_code=404,
            detail=f"Session {session_id} not found"
        )


@app.post("/query", response_model=QueryResponse)
def query_rag(request: QueryRequest):
    """
    Query the RAG system with a question, maintaining conversation context.
    This endpoint can be called by any frontend to get answers from the LangChain RAG system.
    
    Args:
        request: QueryRequest containing the question and optional session_id
        
    Returns:
        QueryResponse with the answer from the RAG system and session_id
    """
    try:
        if not request.question or not request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )
        
        # Check if required API keys are configured
        if not GOOGLE_API_KEY:
            raise HTTPException(
                status_code=500,
                detail="GOOGLE_API_KEY is not configured"
            )
        
        # Generate or use provided session_id
        session_id = request.session_id or str(uuid.uuid4())
        
        # Initialize embedding client
        embedder = CFWorkersAIEmbeddings(
            account_id=CLOUDFLARE_ACCOUNT_ID,
            api_token=CLOUDFLARE_API_TOKEN,
            model=CF_EMBEDDINGS_MODEL
        )
        
        # Build RAG chain with memory enabled
        rag_chain = build_rag_chain(embedder, force_refresh=request.force_refresh, use_memory=True)
        
        # Invoke the chain with the question and session_id for conversation context
        answer = rag_chain(request.question, session_id=session_id)
        
        return QueryResponse(
            question=request.question,
            answer=answer,
            session_id=session_id,
            status="success"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Error processing query: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process query: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)

