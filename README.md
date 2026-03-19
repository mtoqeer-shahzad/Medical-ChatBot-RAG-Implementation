<img width="951" height="448" alt="image" src="https://github.com/user-attachments/assets/7778fbb9-c127-4267-8310-06ba6c575dfb" />
<img width="935" height="433" alt="image" src="https://github.com/user-attachments/assets/09bd549d-a935-4f01-a085-1857ef72a7f9" />
# 🏥 Medical RAG Chatbot

A production-ready Medical Question Answering chatbot built with **Retrieval Augmented Generation (RAG)** pipeline, containerized with Docker and deployed on Render.com.

---

## 🚀 Live Demo

- **Frontend:** https://your-frontend.onrender.com
- **Backend API:** https://your-backend.onrender.com/docs

---

## 🧠 How It Works

```
User Question
      ↓
React Frontend
      ↓
FastAPI Backend
      ↓
FAISS Vector Store (similarity search)
      ↓
Relevant Medical Context Retrieved
      ↓
LLaMA 3 via Groq (answer generation)
      ↓
Answer → User
```

---

## 🛠️ Tech Stack

### Backend
| Technology | Purpose |
|------------|---------|
| FastAPI | REST API framework |
| LangChain | RAG pipeline orchestration |
| FAISS | Vector similarity search |
| LLaMA 3 (Groq) | LLM for answer generation |
| Sentence Transformers | Text embeddings |
| PyPDF | PDF document loading |
| Uvicorn | ASGI server |

### Frontend
| Technology | Purpose |
|------------|---------|
| React | UI framework |
| TypeScript | Type safety |
| Axios | API calls |

### DevOps
| Technology | Purpose |
|------------|---------|
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |
| DockerHub | Image registry |
| Render.com | Cloud deployment |

---

## 📁 Project Structure

```
Madical-Chat-Bot-Using-RAG/
├── app/
│   ├── common/
│   │   ├── custom_exception.py
│   │   └── logger.py
│   ├── components/
│   │   ├── data_loader.py
│   │   ├── embedding.py
│   │   ├── llm.py
│   │   ├── pdf_loader.py
│   │   ├── retriever.py
│   │   └── vector_store.py
│   ├── config/
│   │   └── config.py
│   └── application.py
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   └── App.css
│   ├── Dockerfile
│   └── package.json
├── data/                    # PDF documents
├── vectorstore/             # FAISS index
├── Dockerfile               # Backend
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- Docker & Docker Compose
- Groq API Key → [console.groq.com](https://console.groq.com)
- HuggingFace Token → [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

### 1. Clone Repository
```bash
git clone https://github.com/mtoqeer-shahzad/medical-rag-chatbot.git
cd medical-rag-chatbot
```

### 2. Environment Variables
```bash
cp .env.example .env
```

Add your keys in `.env`:
```
GROQ_API_KEY=your_groq_api_key
HF_TOKEN=your_huggingface_token
```

### 3. Add PDF Documents
```bash
# Place medical PDF files in data/ folder
cp your_medical_docs.pdf data/
```

### 4. Build Vector Store
```bash
pip install -r requirements.txt
python -m app.components.data_loader
```

### 5. Run with Docker Compose
```bash
docker compose up --build
```

### Access
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs

---

## 🐳 Docker

### Pull from DockerHub
```bash
# Backend
docker pull muhammadtoqeer/medical-chatbot-backend:latest

# Frontend
docker pull muhammadtoqeer/medical-chatbot-frontend:latest
```

### Run with Docker Compose
```bash
docker compose up
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/ask` | Ask medical question |
| GET | `/history` | Get chat history |
| DELETE | `/clear` | Clear chat history |

### Example Request
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is diabetes?"}'
```

### Example Response
```json
{
  "question": "What is diabetes?",
  "answer": "Diabetes mellitus is a chronic disease that causes glucose in the blood to be unable to be absorbed into the body's cells."
}
```

---

## 🌐 Deployment

### Render.com

**Backend:**
1. New Web Service → Docker Image
2. Image: `muhammadtoqeer/medical-chatbot-backend:latest`
3. Port: `8000`
4. Add environment variables

**Frontend:**
1. New Web Service → Docker Image
2. Image: `muhammadtoqeer/medical-chatbot-frontend:latest`
3. Port: `3000`

---

## 📊 Features

- ✅ Medical document Q&A using RAG
- ✅ Real-time chat interface
- ✅ Chat history management
- ✅ Suggestion chips for quick questions
- ✅ Typing indicator animation
- ✅ Dark medical theme UI
- ✅ Fully containerized with Docker
- ✅ Production ready

---

## 👨‍💻 Author

**Muhammad Toqeer Shahzad**
- GitHub: [@mtoqeer-shahzad](https://github.com/mtoqeer-shahzad)
- DockerHub: [muhammadtoqeer](https://hub.docker.com/u/muhammadtoqeer)

---

## ⚠️ Disclaimer

This chatbot is for **informational purposes only** and is not a substitute for professional medical advice, diagnosis, or treatment.
