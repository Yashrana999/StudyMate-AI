# 🎓 StudyMate AI

## 👨‍💻 Maintained & Customized by Yash Rana

---

## 📌 Overview

StudyMate AI is an **Agentic AI learning assistant** designed to help students interact with lecture materials using **Retrieval-Augmented Generation (RAG)** and **multi-agent workflows**.

The system enables users to upload PDF notes and perform intelligent learning tasks such as:

* 📄 Summarization
* ❓ Context-aware Q&A
* 🧠 Quiz generation & evaluation
* 📊 Personalized learning feedback

It demonstrates how modern AI systems can combine **retrieval, reasoning, and agent collaboration** to build an end-to-end learning platform.

---

## ✨ Key Features

### 📄 Document Processing

* Upload and process PDF lecture notes
* Intelligent chunking and embedding generation
* Semantic search using vector database

### 🧠 AI Learning Features

* Context-aware document summarization
* Grounded question answering
* AI-generated quizzes
* Automated scoring and evaluation
* Personalized learning reflections

### 🤖 Agentic AI System

* Multiple specialized AI agents for different tasks
* Structured communication between agents
* Task-based model routing for efficiency

### 🖥️ User Experience

* Interactive Streamlit-based UI
* End-to-end workflow: upload → learn → evaluate → reflect

---

## 🏗️ Architecture

StudyMate AI follows a **multi-agent architecture**, where each component is responsible for a specific task:

### 🔹 Core Agents

* **Document Agent** → Processes PDFs and generates embeddings
* **Retrieval Agent** → Fetches relevant content
* **Summary Agent** → Generates summaries
* **QA Agent** → Answers questions using context
* **Quiz Agent** → Creates and evaluates quizzes
* **Reflection Agent** → Provides personalized feedback

### 🔹 Workflow Pipeline

1. Upload lecture notes
2. Extract and process text
3. Generate embeddings
4. Store in vector database
5. Retrieve relevant context
6. Generate AI response
7. Evaluate and reflect

---

## ⚙️ Tech Stack

* **Language:** Python
* **Frontend:** Streamlit
* **AI Framework:** LangChain
* **Architecture:** Multi-Agent System
* **Vector DB:** ChromaDB
* **Embeddings:** Sentence Transformers
* **PDF Processing:** PyMuPDF
* **LLMs:** Groq, OpenRouter

---

## 🚀 Getting Started

### 1. Clone Repository

```bash
git clone https://github.com/<your-username>/studymate-ai.git
cd studymate-ai
```

### 2. Setup Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Application

```bash
streamlit run app.py
```

---

## 💻 Usage

1. Upload a lecture PDF
2. Generate summaries
3. Ask contextual questions
4. Attempt AI-generated quizzes
5. Get personalized learning feedback

---

## 📊 Output

The system provides:

* Structured summaries
* Context-grounded answers
* Quiz evaluation results
* Personalized feedback reports

---

## 🧠 What I Learned

* Building RAG-based AI systems
* Designing multi-agent workflows
* Working with vector databases (ChromaDB)
* Integrating LLMs for real-world applications
* Creating end-to-end AI products

---

## 📈 Future Improvements

* Multi-document support
* Better retrieval + reranking
* Adaptive quizzes based on performance
* Deployment (Docker / Cloud)
* UI/UX enhancements

---

## ⚠️ Disclaimer & Attribution

This project is **implemented and customized by me (Yash Rana)** based on an open-source foundation.

* Original inspiration:
  https://github.com/roshini-nawanjala/StudyMate-AI

This repository demonstrates my understanding and implementation of:

* RAG pipelines
* Agent-based AI systems
* AI-powered learning workflows

It does **not claim full authorship of the base project**, but represents practical implementation and customization.

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

