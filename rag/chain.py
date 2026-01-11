import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.messages import HumanMessage, AIMessage

from rag.retriever import get_retriever
from rag.prompt import RAG_PROMPT
from rag.memory import get_session_history

##LangSmith
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"]=os.getenv("LANGCHAIN_PROJECT", "Portfolio RAG System")


def build_rag_chain(embedding_client, force_refresh=False, use_memory=True):
    """
    Builds and returns the LangChain RAG pipeline with optional conversation memory:
    Retriever → Prompt → LLM → Output parser
    
    Args:
        embedding_client: The embedding client to use
        force_refresh: If True, forces a fresh connection to avoid caching (default: False)
        use_memory: If True, includes conversation history (default: True)
    
    Returns:
        RAG chain function that takes (question, session_id) and returns answer
    """

    retriever = get_retriever(embedding_client, force_refresh=force_refresh)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    # Build the base RAG chain (no memory)
    def build_rag_input(question: str, chat_history: list = None) -> dict:
        """Build input for RAG chain from question and chat history."""
        if chat_history is None:
            chat_history = []
        
        return {
            "question": question,
            "context": retriever.invoke(question),
            "chat_history": chat_history
        }
    
    base_chain = (
        RunnableLambda(lambda x: build_rag_input(x["question"], x.get("chat_history", [])))
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )
    
    # Return a wrapper function that handles session memory
    if use_memory:
        def chain_with_memory(question: str, session_id: str = None):
            """Chain wrapper that manages conversation history."""
            if session_id:
                # Get conversation history for this session
                history = get_session_history(session_id)
                # Convert messages to format expected by prompt
                chat_history = history.messages
            else:
                chat_history = []
            
            # Invoke the chain
            result = base_chain.invoke({
                "question": question,
                "chat_history": chat_history
            })
            
            # Update history
            if session_id:
                history.add_user_message(question)
                history.add_ai_message(result)
            
            return result
        
        return chain_with_memory
    
    # Return simple chain function for non-memory version
    def simple_chain(question: str, session_id: str = None):
        """Simple chain without memory."""
        return base_chain.invoke({
            "question": question,
            "chat_history": []
        })
    
    return simple_chain
