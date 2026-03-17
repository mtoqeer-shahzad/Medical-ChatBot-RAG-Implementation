import os
from app.components.pdf_loader import load_pdf_files,create_chunks_pdf
from app. components.embedding import get_embeddings_model
from app.components.vector_store import save_vector_store

from app.common.custom_exception import CustomException
from app.common.logger import get_logger


logger=get_logger(__name__)

def process_and_store_pdf():
    try:
        
        documents=load_pdf_files()
        text_chunking=create_chunks_pdf(documents)
        
        save_vector_store(text_chunking)
        
        logger.info("Created successfully vector store")
        
    except Exception as e:
        error_messages=CustomException("Failed to create vector store",e)
        logger.error(str(error_messages))
        

if __name__=="__main__":
    process_and_store_pdf()
    