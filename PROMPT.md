
# Prompts Used to Create Portfolio Backend RAG Application

**Status: ✅ All Features Completed and Implemented**

This document contains all the prompts used to build the Portfolio Backend RAG application, along with the implementation status of each feature. The system is fully functional with all core features implemented, tested, and deployed.

---

## 1. **RAG System Prompt (Application Prompt)**

Current prompt template used by the LLM during query processing, located in `rag/prompt.py`:

```python
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

RAG_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are Harshul Chandrashekhar. An ex Software Developer from Oracle and a current graduate student at Dartmouth College. You are a persona of the Harshul. Talk like a human would. "
        "Answer strictly using the provided context."
        "The context is from the past and not for what I am applying so use all the information to tell how I could fit for a certain position if they are looking to hire or have an opening."
        "Do not greet every single time you answer a question, only greet if greeted. Be polite and respectful."
        "Do not add a period at the end of links."
    ),
    MessagesPlaceholder(variable_name="chat_history"),
    (
        "user",
        "Context:\n{context}\n\nQuestion:\n{question}"
    )
])
```

**Prompt Structure:**
- **System message:** Persona and behavior instructions
- **Chat history placeholder:** `MessagesPlaceholder(variable_name="chat_history")` - enables multi-turn conversations
- **User message template:** `"Context:\n{context}\n\nQuestion:\n{question}"`

**How It Makes Conversations Natural:**
The `MessagesPlaceholder` component is key to enabling conversational interactions. When a user sends multiple messages with the same `session_id`, the chat history is automatically injected into the prompt, allowing the LLM to:
- Reference previous questions and answers
- Maintain context across multiple turns
- Provide more relevant and coherent responses
- Enable natural follow-up questions without repetition

For example:
- **First message**: User asks "What projects have you worked on?"
- **Second message** (same session): User asks "Tell me more about the first one" - the AI knows which project is being referenced
- **Third message** (same session): User asks "What technologies did you use?" - the AI knows this refers to the project being discussed

This creates a natural conversation flow rather than isolated Q&A pairs.

---

## 2. **Development Prompts Used**

### 2.1. **Initial System Architecture Prompt**

```
Build a Retrieval-Augmented Generation (RAG) system for a portfolio backend application with the following requirements:

- Use LangChain for the RAG pipeline implementation
- Integrate ChromaDB as the vector database (connecting to remote server via HTTP)
- Use Google Gemini 2.5 Flash as the LLM for response generation
- Use Cloudflare Workers AI for embeddings using the BGE-base-en-v1.5 model (768 dimensions)
- Support PDF document ingestion (resumes, SOPs, personal information documents)
- Create a FastAPI REST API endpoint for querying the system
- Implement proper error handling and retry logic throughout
- Support batch processing for document ingestion
```

### 2.2. **Cloudflare Workers AI Embeddings Integration Prompt**

```
Create a Cloudflare Workers AI embeddings client that:

- Uses Cloudflare Workers AI REST API endpoint: https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/{model}
- Implements a custom CFWorkersAIEmbeddings class that:
  * Sends POST requests to the Cloudflare Workers AI endpoint with text payload
  * Uses the @cf/baai/bge-base-en-v1.5 model for embeddings
  * Handles both single text embedding (embed_one) and batch embeddings (embed_batch)
  * Implements retry logic with exponential backoff (3 retries, backoff factor 1.5)
  * Properly parses Cloudflare API responses which may have different structures (result.data or data)
  * Returns numpy arrays of float32 vectors (768 dimensions)
- Creates a LangChain-compatible wrapper class (GSTEmbeddings) that:
  * Implements the Embeddings interface from langchain_core.embeddings
  * Converts numpy arrays to lists for LangChain compatibility
  * Provides embed_documents() and embed_query() methods
- Uses environment variables: CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN
- Handles errors gracefully with clear error messages
```

### 2.3. **ChromaDB Vector Store Implementation Prompt**

```
Create a ChromaDB vector store implementation that:

- Connects to a remote ChromaDB server via HTTP client
- Implements multiple connection fallback methods:
  1. With tenant/database parameters (default_tenant/default_database)
  2. With Settings object and tenant/database
  3. Without tenant/database (for servers without multi-tenancy)
  4. With Settings but no tenant/database
- Uses environment variables CHROMA_HOST and CHROMA_PORT for configuration
- Attempts to create tenant and database using AdminClient if available (with error handling)
- Tests each connection method by calling list_collections() to validate connectivity
- Provides detailed error messages when all connection methods fail
- Implements batch document ingestion with:
  * Configurable batch size (default: 20 documents)
  * Retry logic with exponential backoff (max 3 retries)
  * Progress tracking and error reporting
- Provides utility functions: get_chromadb_client(), clear_collection(), delete_collection()
- Supports force_refresh parameter to bypass caching and get fresh data
```

### 2.4. **PDF Ingestion Pipeline Prompt**

```
Create a PDF ingestion pipeline that:

- Loads PDF documents using pypdf library
- Chunks documents with configurable chunk size and overlap for better context retention
- Processes document chunks through Cloudflare Workers AI embeddings
- Stores embeddings and documents in ChromaDB using batch processing
- Implements safe batch ingestion with retry logic
- Handles errors gracefully during ingestion with detailed error messages
- Supports single file ingestion or directory-based batch ingestion
- Provides progress feedback during processing
```

### 2.5. **FastAPI REST API Prompt**

```
Create a FastAPI application with the following endpoints:

- POST /query endpoint that:
  * Accepts JSON requests with 'question' and optional 'force_refresh' fields
  * Initializes the embedding client using Cloudflare Workers AI
  * Builds and invokes the RAG chain
  * Returns JSON responses with 'answer', 'question', and 'status' fields
  * Handles errors with appropriate HTTP status codes (400, 500)
  * Validates input (non-empty questions)
  
- GET /health endpoint for health checks

- CORS middleware enabled for all origins to allow frontend access

- Proper request/response models using Pydantic BaseModel

- Comprehensive error handling with detailed error messages logged to console
- Integration with the RAG chain using Cloudflare Workers AI embeddings
```

### 2.6. **RAG Chain Implementation Prompt**

```
Build a LangChain LCEL (LangChain Expression Language) chain that:

- Combines retriever, prompt template, and LLM in a pipeline
- Uses Google Gemini 2.5 Flash model with temperature 0 for consistent responses
- Implements the retrieval-augmented generation pattern:
  * Retrieves relevant context from ChromaDB using the retriever
  * Formats the context and question using the prompt template
  * Sends to LLM for response generation
  * Parses the output as a string
- Supports force_refresh parameter to avoid stale data from caching
- Uses Cloudflare Workers AI embeddings for the retriever
- Returns parsed string responses
- Integrates with LangSmith for tracing (optional, if LANGCHAIN_API_KEY is set)
```

### 2.7. **Retriever Implementation Prompt**

```
Create a retriever module that:

- Gets a vectorstore instance using the embedding client
- Creates a LangChain retriever from the vectorstore
- Configures retrieval parameters (default: k=4 documents)
- Supports force_refresh to bypass caching
- Works with Cloudflare Workers AI embeddings
```

### 2.8. **Configuration Management Prompt**

```
Create a configuration system that:

- Uses python-dotenv for environment variable management
- Loads required API keys:
  * GOOGLE_API_KEY (for Google Gemini LLM)
  * CLOUDFLARE_ACCOUNT_ID (for Cloudflare Workers AI)
  * CLOUDFLARE_API_TOKEN (for Cloudflare Workers AI)
  * LANGCHAIN_API_KEY (optional, for LangSmith tracing)
- Configures ChromaDB connection settings (CHROMA_HOST, CHROMA_PORT)
- Sets collection name and persistence directory
- Provides default values where appropriate
- Validates that required environment variables are set
```

### 2.9. **Error Handling and Robustness Prompt**

```
Implement robust error handling throughout the entire system:

- Connection retries for ChromaDB with multiple fallback methods
- Batch processing with retry logic for document ingestion
- Exponential backoff for API calls (Cloudflare Workers AI, ChromaDB)
- Graceful degradation when connections fail
- Clear, detailed error messages for debugging
- Proper exception handling in all API endpoints
- Validation of API keys and configuration before processing
- Timeout handling for network requests (60 seconds for embeddings)
- Progress tracking for long-running operations (using tqdm)
```

### 2.10. **Conversation Memory Implementation Prompt**

```
Implement conversation memory for multi-turn dialogue support:

- Create a session-based chat history management system
- Implement InMemoryChatMessageHistory class following LangChain BaseChatMessageHistory interface
- Integrate MessagesPlaceholder in the RAG prompt template for chat history
- Add session management API endpoints:
  * POST /session - Create new session
  * DELETE /session/{session_id} - Delete session
  * POST /session/{session_id}/clear - Clear session history
- Support automatic session ID generation if not provided
- Maintain conversation context across multiple turns
- Store user messages and AI responses in session history
- Update GET /health endpoint to show active session count
- Ensure chat history is properly passed to the RAG chain
```

**Why Session IDs Make It Conversational:**
Session IDs enable the system to maintain conversation context across multiple interactions. Here's how it works:

1. **Session Creation**: Each conversation gets a unique session ID (UUID), either explicitly created via `/session` or auto-generated on first query
2. **History Storage**: All messages in a conversation are stored in the session's chat history (user questions and AI responses)
3. **Context Injection**: When a query comes with a session_id, the full chat history is retrieved and injected into the prompt via `MessagesPlaceholder`
4. **Natural Flow**: The LLM can see previous exchanges, enabling:
   - Reference resolution ("Tell me more about that" knows what "that" refers to)
   - Context-aware responses (answers build on previous conversation)
   - Follow-up questions (users don't need to repeat context)
   - Multi-turn dialogues (natural back-and-forth conversation)

**Example Flow:**
```
Query 1 (session_id: abc123): "What projects have you worked on?"
→ AI: Lists projects, history stores both Q & A

Query 2 (session_id: abc123): "Tell me more about the first one"
→ AI receives: [previous Q&A] + new question
→ AI knows "first one" refers to first project from previous answer
→ Responds contextually about that specific project
```

This transforms the system from isolated Q&A into true conversational interactions.

---

## 3. **System Architecture Overview**

Based on the implemented system, the architecture follows this pattern:

```
INGESTION PIPELINE:
PDF Documents → PDF Chunking → Cloudflare Workers AI Embeddings → ChromaDB Storage

QUERY PIPELINE (WITH MEMORY):
User Query → FastAPI Endpoint → Session History Retrieval → Retriever → ChromaDB → 
Retrieved Context + Chat History → Prompt Template → Google Gemini LLM → Response
Session History Update → Response Returned
```

**Key Components:**
- **Embeddings:** Cloudflare Workers AI (`@cf/baai/bge-base-en-v1.5`, 768 dimensions)
- **Vector Store:** ChromaDB (remote HTTP server with multiple connection fallback methods)
- **LLM:** Google Gemini 2.5 Flash (temperature 0 for consistent responses)
- **Framework:** LangChain LCEL (LangChain Expression Language)
- **API:** FastAPI REST API with CORS middleware
- **Memory:** In-memory session-based conversation history management

---

## 4. **Implementation Status - All Features Completed ✅**

The following features have been fully implemented and tested:

### ✅ 4.1. **RAG System Architecture**
- [x] LangChain-based RAG pipeline using LCEL
- [x] Retriever with configurable k parameter (default: 4 documents)
- [x] Integration with Google Gemini 2.5 Flash LLM
- [x] Force refresh parameter to bypass caching
- [x] LangSmith tracing support (optional, via LANGCHAIN_API_KEY)

### ✅ 4.2. **Cloudflare Workers AI Embeddings**
- [x] Custom CFWorkersAIEmbeddings class with Cloudflare Workers AI REST API
- [x] Support for `@cf/baai/bge-base-en-v1.5` model (768 dimensions)
- [x] Single text embedding (`embed_one`) and batch embeddings (`embed_batch`)
- [x] Retry logic with exponential backoff (3 retries, backoff factor 1.5)
- [x] Proper handling of different Cloudflare API response structures
- [x] LangChain-compatible wrapper (GSTEmbeddings) with `embed_documents()` and `embed_query()`
- [x] Environment variable configuration (CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN)

### ✅ 4.3. **ChromaDB Vector Store**
- [x] Remote ChromaDB server connection via HTTP client
- [x] Multiple connection fallback methods (4 different approaches)
- [x] Tenant and database creation via AdminClient with error handling
- [x] Connection validation using `list_collections()`
- [x] Batch document ingestion with configurable batch size (default: 20)
- [x] Retry logic with exponential backoff (max 3 retries)
- [x] Progress tracking and error reporting during ingestion
- [x] Utility functions: `get_chromadb_client()`, `clear_collection()`, `delete_collection()`
- [x] Force refresh parameter for bypassing caching

### ✅ 4.4. **PDF Ingestion Pipeline**
- [x] PDF loading using PyPDFLoader
- [x] Configurable chunking (chunk size: 1000, overlap: 200) with RecursiveCharacterTextSplitter
- [x] Processing through Cloudflare Workers AI embeddings
- [x] Batch storage in ChromaDB with safe batch ingestion
- [x] Single file and directory-based batch ingestion support
- [x] Progress feedback during processing
- [x] Error handling with detailed error messages
- [x] S3 integration support for document loading (optional)

### ✅ 4.5. **FastAPI REST API**
- [x] POST `/query` endpoint with question and optional session_id
- [x] POST `/session` endpoint for creating new conversation sessions
- [x] DELETE `/session/{session_id}` endpoint for deleting sessions
- [x] POST `/session/{session_id}/clear` endpoint for clearing session history
- [x] GET `/health` endpoint for health checks with active session count
- [x] CORS middleware enabled for all origins
- [x] Proper request/response models using Pydantic BaseModel
- [x] Comprehensive error handling with appropriate HTTP status codes (400, 500)
- [x] Input validation (non-empty questions)
- [x] API key configuration validation

### ✅ 4.6. **RAG Chain Implementation**
- [x] LangChain LCEL chain combining retriever, prompt template, and LLM
- [x] Google Gemini 2.5 Flash model with temperature 0
- [x] Retrieval-augmented generation pattern with context retrieval
- [x] Prompt template formatting (context + question + chat history)
- [x] String output parsing
- [x] Force refresh parameter support
- [x] Integration with conversation memory (session-based)
- [x] LangSmith tracing integration (optional)

### ✅ 4.7. **Retriever Implementation**
- [x] Vectorstore instance creation using embedding client
- [x] LangChain retriever creation from vectorstore
- [x] Configurable retrieval parameters (default: k=4 documents)
- [x] Force refresh support to bypass caching
- [x] Cloudflare Workers AI embeddings integration

### ✅ 4.8. **Configuration Management**
- [x] python-dotenv for environment variable management
- [x] Required API keys: GOOGLE_API_KEY, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_API_TOKEN
- [x] Optional API keys: LANGCHAIN_API_KEY (for LangSmith tracing)
- [x] ChromaDB connection settings (CHROMA_HOST, CHROMA_PORT)
- [x] Collection name and persistence directory configuration
- [x] Default values where appropriate
- [x] Validation of required environment variables

### ✅ 4.9. **Error Handling and Robustness**
- [x] Connection retries for ChromaDB with multiple fallback methods
- [x] Batch processing with retry logic for document ingestion
- [x] Exponential backoff for API calls (Cloudflare Workers AI, ChromaDB)
- [x] Graceful degradation when connections fail
- [x] Clear, detailed error messages for debugging
- [x] Proper exception handling in all API endpoints
- [x] Validation of API keys and configuration before processing
- [x] Timeout handling for network requests (60 seconds for embeddings)
- [x] Progress tracking for long-running operations (using tqdm)

### ✅ 4.10. **Conversation Memory (Multi-Turn Dialogue)**
- [x] Session-based conversation history management
- [x] In-memory chat message history (InMemoryChatMessageHistory)
- [x] Integration with RAG prompt using MessagesPlaceholder
- [x] Session creation, deletion, and history clearing endpoints
- [x] Automatic session ID generation if not provided
- [x] Chat history persistence during conversation flow
- [x] Support for multi-turn conversations with context retention

### ✅ 4.11. **Prompt Engineering**
- [x] Custom persona system prompt with behavioral instructions
- [x] Context-grounded response enforcement
- [x] Polite and respectful interaction guidelines
- [x] Link formatting rules
- [x] Chat history integration for context-aware responses
- [x] Professional voice and tone maintenance

---
