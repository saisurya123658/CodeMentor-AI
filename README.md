# 🚀 CodeMentor-AI

<div align="center">

# 🤖 AI-Powered Local Coding Mentor using RAG + Ollama + LangChain

An intelligent AI coding mentor that answers programming questions using your own knowledge base. Built with Retrieval-Augmented Generation (RAG), LangChain, ChromaDB, and Ollama to provide accurate, offline, context-aware coding assistance.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green?style=for-the-badge)
![Ollama](https://img.shields.io/badge/LLM-Ollama-black?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-orange?style=for-the-badge)
![Sentence Transformers](https://img.shields.io/badge/Embeddings-SentenceTransformers-red?style=for-the-badge)

</div>

---

# 🌟 Project Overview

CodeMentor-AI is a local AI-powered coding assistant designed to help developers and students learn programming more effectively.

Instead of relying solely on general-purpose LLM knowledge, the application uses Retrieval-Augmented Generation (RAG) to search your own programming documents before generating answers.

Everything runs locally using Ollama, ensuring privacy, fast response times, and zero API costs.

---

# ✨ Features

## 🤖 AI Coding Assistant

- Ask programming questions
- Context-aware responses
- Offline AI assistant
- Multi-turn conversations
- Fast local inference

---

## 📚 Knowledge Base

- Import PDF documents
- Import programming notes
- Store technical documentation
- Automatic text chunking
- Semantic indexing

---

## 🔍 Retrieval-Augmented Generation (RAG)

- Semantic document search
- Context retrieval
- Relevant chunk selection
- Grounded AI responses
- Reduced hallucinations

---

## 🧠 AI Models

Supports local LLMs through Ollama.

Examples:

- Llama 3
- Mistral
- Gemma
- Phi
- DeepSeek

---

## 🗄️ Vector Database

- ChromaDB
- Persistent storage
- Fast similarity search
- Embedding-based retrieval

---

# 🧠 How It Works

```text
User Question
       │
       ▼
Embedding Generation
       │
       ▼
Semantic Search
       │
       ▼
Relevant Documents
       │
       ▼
LangChain Prompt
       │
       ▼
Ollama LLM
       │
       ▼
Accurate AI Answer
```

---

# 🏗️ System Architecture

```text
            User
              │
              ▼
        Python CLI
              │
              ▼
         LangChain
              │
      ┌───────┴────────┐
      ▼                ▼
 ChromaDB         Ollama LLM
      │                │
      └───────┬────────┘
              ▼
      Context-Aware Answer
```

---

# 🛠️ Technology Stack

## 💻 Programming Language

- Python

---

## 🤖 Artificial Intelligence

- LangChain
- Ollama
- Sentence Transformers

---

## 📚 Retrieval

- Retrieval-Augmented Generation (RAG)
- Recursive Text Splitter
- Semantic Search

---

## 🗄️ Database

- ChromaDB

---

## 📄 Supported Documents

- PDF
- Text Files

---

# 📂 Project Structure

```text
CodeMentor-AI/
│
├── knowledge/
│   ├── README.md
│   └── .gitkeep
│
├── chroma_db/
│
├── ingest.py
├── mentor.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/CodeMentor-AI.git
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📦 Install Ollama

Download Ollama

https://ollama.com

Pull a model

```bash
ollama pull llama3
```

Start Ollama

```bash
ollama serve
```

---

# 📚 Add Knowledge

Place your PDFs inside

```text
knowledge/
```

Example

```text
knowledge/
├── Python.pdf
├── Java.pdf
├── DSA.pdf
```

---

# 📥 Build Vector Database

```bash
python ingest.py
```

This will

- Read PDFs
- Split text
- Generate embeddings
- Store vectors in ChromaDB

---

# 💬 Start AI Mentor

```bash
python mentor.py
```

Example

```
You:
Explain Java Streams.

AI:
Java Streams provide a functional approach to processing collections...
```

---

# 📡 Workflow

```text
Add PDFs
      │
      ▼
Run ingest.py
      │
      ▼
Generate Embeddings
      │
      ▼
Store in ChromaDB
      │
      ▼
Ask Questions
      │
      ▼
Retrieve Context
      │
      ▼
Generate AI Response
```

---

# 🔍 Retrieval Pipeline

```text
Question
    │
Embedding
    │
Similarity Search
    │
Top-K Chunks
    │
Prompt Construction
    │
Ollama
    │
Final Answer
```

---

# 🚀 Example Questions

- Explain Dependency Injection.
- What is JWT Authentication?
- Difference between HashMap and TreeMap.
- Explain SOLID Principles.
- How does React Virtual DOM work?
- Explain Docker containers.
- What is Redis?
- Explain System Design basics.

---

# 🔒 Advantages

- 100% Offline
- No OpenAI API Cost
- Privacy Friendly
- Fast Responses
- Custom Knowledge Base
- Easy to Extend

---

# 🧪 Testing

Tested Components

- PDF Ingestion
- Document Chunking
- Embedding Generation
- ChromaDB Storage
- Semantic Retrieval
- Ollama Integration
- AI Response Generation

---

# 🚀 Future Enhancements

- Streamlit Web Interface
- Voice Input
- Code Generation
- Quiz Generator
- Flashcards
- Multi-PDF Collections
- GitHub Repository Ingestion
- YouTube Transcript Support
- AI Agent Workflow
- Code Review Assistant

---

# 📜 License

This project is intended for

- Learning
- AI Research
- Educational Purposes
- RAG Experimentation
- Open Source Development

---

# ❤️ Built With

- Python
- LangChain
- Ollama
- ChromaDB
- Sentence Transformers
- RAG
- HuggingFace Embeddings

---

# 👨‍💻 Developer

```text
Surya
Full Stack Developer | MERN Stack Developer | AI Enthusiast
```

---

# 🤝 Contributing

Contributions are welcome!

Steps

```text
Fork
   ↓
Clone
   ↓
Create Branch
   ↓
Commit
   ↓
Push
   ↓
Open Pull Request
```

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

---

<div align="center">

# 🚀 CodeMentor-AI

### Learn Smarter • Code Better • Build Faster

⭐ Powered by RAG + LangChain + Ollama

</div>
