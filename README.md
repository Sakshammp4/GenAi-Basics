# 🤖 Gen AI Learning Repository

[![Python](https://img.shields.io/badge/Python-3.13+-blue?logo=python&logoColor=white)](https://python.org)
[![Groq](https://img.shields.io/badge/Groq-API-purple?logo=openai&logoColor=white)](https://groq.com)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-green?logo=database&logoColor=white)](https://chromadb.com)
[![License](https://img.shields.io/badge/Learning-Gen_AI-orange)]()

> **My hands-on learning journey while preparing for Generative AI** 🚀

This repository contains practical implementations of core Gen AI concepts, from basic LLM interactions to advanced RAG systems. Each file is a self-contained learning module with detailed comments and examples.

---

## 📚 Learning Modules

### 🔰 Fundamentals
| File | Description | Key Concepts |
|------|-------------|--------------|
| [`Basics_llm.py`](./Basics_llm.py) | LLM API basics | API calls, models, temperature, tokens |
| [`Prompt_engineering.py`](./Prompt_engineering.py) | Prompt engineering techniques | Zero-shot, Few-shot, Chain-of-Thought, Role prompting |
| [`Simple_chatbot.py`](./Simple_chatbot.py) | Conversational AI | Chat history, system messages, context management |

### 🛠️ Advanced Features
| File | Description | Key Concepts |
|------|-------------|--------------|
| [`function_calling.py`](./function_calling.py) | LLM Tool Use | Function schemas, tool calling, API integration |
| [`structured_outputs.py`](./structured_outputs.py) | JSON Extraction | Schema validation, Pydantic-style output, data parsing |

### 🔍 RAG & Vector Databases
| File | Description | Key Concepts |
|------|-------------|--------------|
| [`embeddings_intro.py`](./embeddings_intro.py) | Text Embeddings | Sentence transformers, cosine similarity, semantic search |
| [`vector_db_basics.py`](./vector_db_basics.py) | Vector Databases | ChromaDB, collections, queries, metadata |
| [`basic_rag_system.py`](./basic_rag_system.py) | Complete RAG Pipeline | Retrieval, Augmentation, Generation, knowledge bases |

---

## 🏗️ Tech Stack

```
┌─────────────────────────────────────────────────────────┐
│                    🎯 LLM Provider                       │
│                     Groq API                           │
│         (Llama2, Llama3, Mixtral, etc.)                │
├─────────────────────────────────────────────────────────┤
│                  🔍 Embeddings                           │
│          Sentence Transformers (MiniLM)               │
├─────────────────────────────────────────────────────────┤
│                 🗄️ Vector Storage                        │
│                    ChromaDB                             │
├─────────────────────────────────────────────────────────┤
│                   🐍 Python 3.13+                        │
└─────────────────────────────────────────────────────────┘
```

**Dependencies:**
- `groq` - LLM API client
- `chromadb` - Vector database
- `sentence-transformers` - Text embeddings
- `python-dotenv` - Environment management
- `numpy`, `scikit-learn` - Math utilities

---

## 🚀 Quick Start

1. **Clone & Setup**
```bash
git clone <your-repo-url>
cd Transformer
pip install -r requirements.txt  # Install dependencies
```

2. **Configure API Keys**
```bash
# Create .env file
cp .env.example .env
# Edit .env with your GROQ_API_KEY
```

3. **Run Examples**
```bash
python Basics_llm.py          # Start with basics
python basic_rag_system.py    # Try the RAG system
```

---

## 🎯 Learning Path

```
Week 1: Fundamentals
├── Basics_llm.py          → Understanding API calls
├── Prompt_engineering.py  → Mastering prompts
└── Simple_chatbot.py      → Building conversations

Week 2: Advanced Patterns
├── function_calling.py    → Tool use & integrations
└── structured_outputs.py  → Reliable data extraction

Week 3: RAG Systems
├── embeddings_intro.py    → Understanding vectors
├── vector_db_basics.py    → Database operations
└── basic_rag_system.py    → Production-ready RAG
```

---

## 📊 Concepts Covered

| Concept | Implementation | Status |
|---------|---------------|--------|
| LLM API Integration | Groq | ✅ |
| Prompt Engineering | 5 techniques | ✅ |
| Conversational AI | Chat history | ✅ |
| Function Calling | Tool use | ✅ |
| Structured Output | JSON extraction | ✅ |
| Text Embeddings | Sentence-BERT | ✅ |
| Vector Database | ChromaDB | ✅ |
| RAG Pipeline | Complete system | ✅ |

---

## 💡 Key Takeaways

- **🔑 Prompt Engineering**: Clear, specific prompts with examples yield better results
- **🧠 Context Matters**: Conversation history and system messages shape LLM behavior
- **⚙️ Function Calling**: LLMs can interact with external tools and APIs
- **📐 Embeddings**: Text → Numbers → Similarity search
- **🔎 RAG**: Combine retrieval + generation for accurate, grounded answers

---

## 📝 Note

> This repository is for **educational purposes** - part of my Gen AI preparation journey. Each script includes detailed comments explaining the "why" behind the code.

---

## 🔗 Connect With Me

<p align="center">
  <a href="https://www.youtube.com/@SakshaM700X/videos" target="_blank">
    <img src="https://img.shields.io/badge/YouTube-FF0000?logo=youtube&logoColor=white&style=for-the-badge" alt="YouTube"/>
  </a>
  &nbsp;
  <a href="https://www.linkedin.com/in/sakshamgupta036/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?logo=linkedin&logoColor=white&style=for-the-badge" alt="LinkedIn"/>
  </a>
  &nbsp;
  <a href="https://github.com/Sakshammp4" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-100000?logo=github&logoColor=white&style=for-the-badge" alt="GitHub"/>
  </a>
</p>

---

## 🌟 Show Your Support

If you find this helpful in your Gen AI journey, give it a ⭐️!

<p align="center">
  <b>Made with ❤️ by Saksham Gupta</b>
</p>
