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
- **Natural Conversations**: Responds in a way that reflects my professional voice and thinking
- **Real-time Processing**: Fast query responses powered by efficient vector search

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

- **Vector Database**: ChromaDB for embedding storage and retrieval
- **Embedding Model**: Cloudflare Workers AI
- **LLM**: Large Language Model for response generation
- **RAG Framework**: Custom retrieval-augmented generation implementation

## 📈 Current Status: v1

This is the first iteration of the system, grounded exclusively in my resume content. The roadmap includes:

- [ ] Expanding context beyond resume (blog posts, project documentation)
- [ ] Improving chunking strategies for better retrieval
- [ ] Fine-tuning response generation for more natural conversation
- [ ] Adding conversation memory for multi-turn dialogue
- [ ] Implementing feedback loops for continuous improvement


## 🤝 Why This Exists

Traditional portfolio websites are static showcases. This project makes professional profiles interactive, allowing potential collaborators, employers, or curious visitors to explore my background through conversation rather than scrolling through walls of text.

It's not meant to replace human interaction - rather, it makes starting one more natural and informed.

## 📫 Get in Touch

While the AI persona can answer many questions, I still love actual conversations! Feel free to reach out directly through the contact options on [harshulc.com](https://harshulc.com).

---

*"Making professional profiles more human through AI"*
