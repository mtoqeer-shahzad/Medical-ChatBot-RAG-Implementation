import os
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.common.custom_exception import CustomException
from app.common.logger import get_logger

from app.config.config import DB_FAISS_PATH,DATA_PATH,CHUNK_SIZE,CHUNK_OVERLAP


logger=get_logger(__name__)


def load_pdf_files():
    
    try:
        if not os.path.exists(DATA_PATH):
            raise CustomException("Date is not exists")
        logger.info(f"loading files from :{DATA_PATH}") 

        loader=DirectoryLoader(DATA_PATH,glob="*.pdf",loader_cls=PyPDFLoader)

        documents=loader.load()

        if not documents:
            logger.wraning("no pdf were found")
        else:
            logger.info(f"Successfully fetch documents from{len(documents)}")
        return documents


    except Exception as e:
        error_message=CustomException("failed to load pdf",e)
        logger.error(error_message)
        return []

def create_chunks_pdf(documents):

    try:
        if not documents:
            raise CustomException("No pdf were found")
        logger.info(f"splitting {len(documents)} into chunks")

        text_spilitter=RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE,chunk_overlap=CHUNK_OVERLAP)
        text_chunks=text_spilitter.split_documents(documents)

        logger.info(f"Generated chunk in {len(text_chunks)} text chunks")

        return text_chunks
    except Exception as e:
        error_message = CustomException("Failed to generate chunks" , e)
        logger.error(str(error_message))
        return []



    

