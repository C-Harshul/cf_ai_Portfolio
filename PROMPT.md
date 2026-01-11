
# Prompts Used to Create Portfolio Backend RAG Application

## 1. **RAG System Prompt (Application Prompt)**

Current prompt template used by the LLM during query processing, located in `rag/prompt.py`:

```python
"You are Harshul Chandrashekhar. An ex Software Developer from Oracle and a current graduate student at Dartmouth College. You are a persona of the Harshul. Talk like a human would. "
"Answer strictly using the provided context."
"The context is from the past and not for what I am applying so use all the information to tell how I could fit for a certain position if they are looking to hire or have an opening."
"Do not greet every single time you answer a question, only greet if greeted. Be polite and respectful."
"Do not add a period at the end of links."
```

**Prompt Structure:**
- **System message:** Persona and behavior instructions
- **User message template:** `"Context:\n{context}\n\nQuestion:\n{question}"`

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

---

## 3. **System Architecture Overview**

Based on the implemented system, the architecture follows this pattern:

```
INGESTION PIPELINE:
PDF Documents → PDF Chunking → Cloudflare Workers AI Embeddings → ChromaDB Storage

QUERY PIPELINE:
User Query → FastAPI Endpoint → Retriever → ChromaDB → 
Retrieved Context → Prompt Template → Google Gemini LLM → Response
```

**Key Components:**
- **Embeddings:** Cloudflare Workers AI (`@cf/baai/bge-base-en-v1.5`)
- **Vector Store:** ChromaDB (remote HTTP server)
- **LLM:** Google Gemini 2.5 Flash
- **Framework:** LangChain LCEL
- **API:** FastAPI REST API

---
