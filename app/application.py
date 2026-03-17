from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.components.retriever import create_qa_chain
from app.common.logger import get_logger
from dotenv import load_dotenv
import os

load_dotenv()
logger = get_logger(__name__)

app = FastAPI(title="Medical Chat Bot Web App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    question: str
    answer: str

chat_history = []

@app.get("/")
def root():
    return {"status": "Medical chatbot is running... 🚀"}

@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    try:
        qa_chain = create_qa_chain()
        if qa_chain is None:
            raise Exception("QA chain could not be created")

        response = qa_chain.invoke({"query": request.question})
        result = response.get("result", "No Response")

        chat_history.append({"role": "user", "content": request.question})
        chat_history.append({"role": "assistant", "content": result})

        return AnswerResponse(question=request.question, answer=result)

    except Exception as e:
        logger.error(str(e))
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history():
    return {"history": chat_history}

@app.delete("/clear")
def clear_history():
    chat_history.clear()
    return {"message": "History cleared ✅"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.application:app", host="0.0.0.0", port=8000, reload=False)