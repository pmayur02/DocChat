# 📄 DocChat (Python GenAI Project)

A simple Generative AI project that allows users to upload a pdf file and ask questions about its content.  
The system reads the file, processes the content, and generates context-aware answers using an LLM.

---

## 🚀 Features

- 📂 Read content from a pdf file
- ✂️ Text chunking for better context handling
- 🔎 Semantic search using embeddings
- 🤖 AI-powered question answering
- 🧠 Context-based responses (answers strictly from document)

---

## 🛠 Tech Stack

- Python
- FastAPI
- HuggingFace API
- Embeddings
- Vector Store (ChromaDB)

---

## ⚙️ How It Works

1. User provides a pdf file.
2. The file content is read and split into chunks.
3. Each chunk is converted into embeddings.
4. Embeddings are stored in a vector database.
5. When the user asks a question:
   - The system finds relevant chunks.
   - Sends context + question to LLM.
   - Returns a precise answer.

---

## ▶️ Installation

```bash
git clone https://github.com/pmayur02/DocChat
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file and add:

```env
API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
python main.py
```

Then:

```
Enter your question:
```

---

## 💡 Example

**Document Content:**
```
Python is a high-level programming language created by Guido van Rossum.
```

**User Question:**
```
Who created Python?
```

**Answer:**
```
Python was created by Guido van Rossum.
```

## 🎯 Learning Outcomes

- Practical understanding of embeddings
- Semantic search implementation
- Context-aware prompting
- Basic RAG (Retrieval-Augmented Generation) pipeline
- Working with LLM APIs in Python

---

## 🔮 Future Improvements
- Authentication system
- Chat history memory

---
