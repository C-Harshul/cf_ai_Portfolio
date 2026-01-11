# Portfolio Backend - AI-Powered Persona

An intelligent backend system that powers an interactive AI persona for my portfolio website. Instead of a static profile, visitors can have meaningful conversations about my experience, projects, and professional journey.

## 🎯 The Inspiration

Inspired by Black Mirror's "Be Right Back" episode, this project explores how AI can create a more interactive professional presence. While profile websites traditionally serve as digital resumes, this system enables natural conversations about my work, problem-solving approach, and qualifications.

**Try it live:** [harshulc.com](https://harshulc.com) - Click "Chat with me" (Persona)

## 🏗️ Architecture Overview

This project implements a Retrieval-Augmented Generation (RAG) system with two main pipelines:

### Ingestion Pipeline (Blue)
Processes and embeds context from my resume into a vector database:
- **PDF Chunking**: Breaks down resume content into manageable pieces
- **Cloudflare Workers AI**: Leverages Cloudflare's embedding model to generate vector representations
- **ChromaDB**: Stores embeddings for efficient similarity search

### Query Pipeline (Green)
Handles real-time conversations with context-aware responses:
- **Web Interface**: User submits queries through the chat interface
- **LLM Processing**: Combines user query with retrieved context
- **RAG System**: Retriever fetches relevant chunks from ChromaDB based on semantic similarity
- **Response Generation**: Returns contextually grounded answers about my experience

<img width="1439" height="745" alt="image" src="https://github.com/user-attachments/assets/9e503e2f-71c1-4d7a-bdd2-2164f27940ec" />

## 🚀 Key Features

- **Context-Grounded Responses**: All answers are based on actual experiences and projects from my resume
- **Semantic Search**: Uses vector embeddings for intelligent context retrieval
- **Multi-Turn Conversations**: Maintains conversation context with session-based memory
- **Natural Conversations**: Responds in a way that reflects my professional voice and thinking
- **Real-time Processing**: Fast query responses powered by efficient vector search
- **Session Management**: REST API endpoints for creating, managing, and clearing conversation sessions
- **Batch Document Ingestion**: Efficient PDF processing with configurable chunking strategies
- **Robust Error Handling**: Comprehensive retry logic with exponential backoff for all API calls
- **Health Monitoring**: Built-in health check endpoint for system status monitoring

## 💡 Cloudflare Integration

The ingestion pipeline leverages **Cloudflare Workers AI** for the embedding generation:

- Processes resume content through Cloudflare's embedding model
- Generates high-quality vector representations for semantic search
- Enables efficient, scalable data ingestion
- Provides the foundation for accurate context retrieval during conversations

This choice allows the system to create meaningful embeddings that capture the semantic meaning of my experiences, making the retrieval system highly effective at finding relevant context for user queries.

## 🗣️ Example Conversations

Try asking questions like:

- "What drives you?"
- "What projects have you worked on?"
- "What work have you done that qualifies you for a Software Engineer role at Cloudflare?"
- "Tell me about your experience with distributed systems"
- "What's your approach to problem-solving?"

## 🛠️ Technical Stack

- **Vector Database**: ChromaDB (remote HTTP server) for embedding storage and retrieval
- **Embedding Model**: Cloudflare Workers AI (`@cf/baai/bge-base-en-v1.5`, 768 dimensions)
- **LLM**: Google Gemini 2.5 Flash for response generation
- **RAG Framework**: LangChain LCEL (LangChain Expression Language) pipeline
- **API Framework**: FastAPI with CORS middleware for frontend integration
- **Conversation Memory**: In-memory session-based chat history management
- **PDF Processing**: PyPDF with RecursiveCharacterTextSplitter for intelligent chunking

## 📈 Current Status: v1.0 (Complete)

This first version includes a fully functional RAG system with all core features implemented:

- ✅ **Complete RAG Pipeline**: LangChain-based retrieval-augmented generation with Google Gemini 2.5 Flash
- ✅ **Vector Database Integration**: Remote ChromaDB server with multiple connection fallback methods
- ✅ **Cloudflare Workers AI Embeddings**: Custom embeddings client with batch processing and retry logic
- ✅ **PDF Ingestion System**: Document loading, chunking, and batch processing with progress tracking
- ✅ **FastAPI REST API**: Comprehensive API endpoints for querying, session management, and health checks
- ✅ **Conversation Memory**: Multi-turn dialogue support with session-based chat history
- ✅ **Error Handling**: Robust retry logic with exponential backoff for all external API calls
- ✅ **Configuration Management**: Environment-based configuration with validation
- ✅ **Frontend Integration**: CORS-enabled API for seamless frontend connectivity

### Future Enhancements

- [ ] Expand context beyond resume (blog posts, project documentation)
- [ ] Implement persistent storage for conversation history (Redis/Database)
- [ ] Add feedback mechanisms for continuous improvement
- [ ] Advanced chunking strategies for better retrieval performance
- [ ] Analytics and monitoring dashboard


## 🤝 Why This Exists

Traditional portfolio websites are static showcases. This project makes professional profiles interactive, allowing potential collaborators, employers, or curious visitors to explore my background through conversation rather than scrolling through walls of text.

It's not meant to replace human interaction - rather, it makes starting one more natural and informed.

## 📫 Get in Touch

While the AI persona can answer many questions, I still love actual conversations! Feel free to reach out directly through the contact options on [harshulc.com](https://harshulc.com).

## 💬 Making It Conversational with Session IDs

The system uses **session-based conversation management** to enable natural, multi-turn dialogues. Each conversation session maintains its own chat history, allowing the AI to remember context from previous messages in the same conversation.

### How Session IDs Work

**Session IDs** are unique identifiers that link multiple messages together into a coherent conversation thread. When you use the same `session_id` across multiple requests, the AI maintains context and can reference previous exchanges.

### Creating and Using Sessions

1. **Create a new session** (optional - session IDs are auto-generated if not provided):
   ```bash
   curl -X POST http://localhost:8002/session
   # Response: { "session_id": "abc123-def456-...", "message": "Session created successfully" }
   ```

2. **Send messages with the session ID**:
   ```bash
   # First message
   curl -X POST http://localhost:8002/query \
     -H "Content-Type: application/json" \
     -d '{"question": "What projects have you worked on?", "session_id": "abc123-def456-..."}'
   
   # Follow-up message (AI remembers the previous context)
   curl -X POST http://localhost:8002/query \
     -H "Content-Type: application/json" \
     -d '{"question": "Tell me more about the first one", "session_id": "abc123-def456-..."}'
   ```

3. **Auto-generated sessions**: If you don't provide a `session_id`, one is automatically created and returned in the response:
   ```bash
   curl -X POST http://localhost:8002/query \
     -H "Content-Type: application/json" \
     -d '{"question": "What drives you?"}'
   # Response includes: { "session_id": "auto-generated-uuid", ... }
   ```

### Conversation Flow Example

```
User: "What technologies do you know?"
AI: "I have experience with Python, Java, distributed systems..."

User (same session): "Have you used any cloud platforms?"  ← AI knows this is a follow-up
AI: "Yes, based on my previous experience, I've worked with AWS and have deployed..."

User (same session): "Which one do you prefer?"
AI: "For this type of project, AWS would be ideal because..."  ← Context-aware response
```

### Benefits of Session-Based Conversations

- **Context Retention**: The AI remembers what was discussed earlier in the conversation
- **Natural Follow-ups**: Users can ask "Tell me more about that" without repeating context
- **Improved Relevance**: Responses are more contextual and relevant to the ongoing discussion
- **Multi-Turn Dialogue**: Enables back-and-forth conversations rather than isolated Q&A

### Session Management

- **Clear History**: Remove all messages from a session while keeping the session alive:
  ```bash
  curl -X POST http://localhost:8002/session/{session_id}/clear
  ```

- **Delete Session**: Completely remove a session and all its history:
  ```bash
  curl -X DELETE http://localhost:8002/session/{session_id}
  ```

- **Check Active Sessions**: View how many active sessions exist:
  ```bash
  curl http://localhost:8002/health
  # Response: { "status": "healthy", "active_sessions": 5, ... }
  ```

### Technical Implementation

The conversation memory is managed through:
- **InMemoryChatMessageHistory**: Stores chat messages for each session in memory
- **MessagesPlaceholder**: Integrates chat history into the LangChain prompt template
- **Session Store**: Dictionary mapping session IDs to their chat histories
- **Automatic Context Building**: Chat history is automatically included in each request with a session ID

This enables the LLM to see the full conversation context, making responses more coherent and contextually aware.

## 📚 API Endpoints

The FastAPI backend provides the following endpoints:

- **POST `/query`**: Query the RAG system with a question
  - Request: `{ "question": str, "session_id": str (optional), "force_refresh": bool (optional) }`
  - Response: `{ "answer": str, "question": str, "session_id": str, "status": str }`
  - **Note**: If `session_id` is not provided, a new one is automatically generated and returned

- **POST `/session`**: Create a new conversation session
  - Response: `{ "session_id": str, "message": str }`

- **DELETE `/session/{session_id}`**: Delete a conversation session and all its history

- **POST `/session/{session_id}/clear`**: Clear conversation history for a session (keeps session alive)

- **GET `/health`**: Health check endpoint
  - Response: `{ "status": str, "service": str, "active_sessions": int }`

## 🔧 Setup & Installation

### Prerequisites

- Python 3.9+
- ChromaDB server running (remote or local)
- Environment variables configured (see `.env.example`)

### Installation

```bash
# Clone the repository
git clone https://github.com/C-Harshul/cf_ai_Portfolio.git
cd cf_ai_Portfolio

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
export CLOUDFLARE_ACCOUNT_ID=your_account_id
export CLOUDFLARE_API_TOKEN=your_api_token
export GOOGLE_API_KEY=your_google_api_key
export CHROMA_HOST=your_chroma_host
export CHROMA_PORT=8000

# Ingest documents
python ingest_documents.py documents/

# Run the API server
uvicorn rag.api:app --host 0.0.0.0 --port 8002 --reload
```

---

*"Making professional profiles more human through AI"*
