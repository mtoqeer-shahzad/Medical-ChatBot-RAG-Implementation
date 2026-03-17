from langchain_community.vectorstores import FAISS
import os
from app.common.custom_exception import CustomException
from app.common.logger import get_logger
from app.components.embedding import get_embeddings_model
from app.config.config import DB_FAISS_PATH

logger = get_logger(__name__)

def load_vector_store():
    try:
        if not os.path.exists(DB_FAISS_PATH):
            logger.warning("No vector store found")
            return None

        logger.info("Loading Vector Store...")
        embedding_model = get_embeddings_model()
        
        return FAISS.load_local(
            DB_FAISS_PATH,
            embedding_model,
            allow_dangerous_deserialization=True
        )

    except Exception as e:
        error_message = CustomException("Failed to load vector store", e)
        logger.error(str(error_message))
        return None

def save_vector_store(text_chunks):
    try:
        if not text_chunks:
            raise CustomException("No chunks found")
        
        logger.info("Generating embeddings for vector store...")
        embedding_model = get_embeddings_model()
        
        db = FAISS.from_documents(text_chunks, embedding_model)
        
        logger.info("Saving vector store...")
        db.save_local(DB_FAISS_PATH)
        
        logger.info("Vector store created successfully ✅")
        return db

    except Exception as e:
        error_message = CustomException("Failed to create vectorstore", e)
        logger.error(str(error_message))
        return None