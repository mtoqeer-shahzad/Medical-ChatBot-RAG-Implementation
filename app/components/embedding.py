from langchain_huggingface import HuggingFaceEmbeddings

from app.common.custom_exception import CustomException
from app.common.logger import get_logger

logger=get_logger(__name__)

def get_embeddings_model():
    try:
        logger.info("Initializibg our Embedding Models")
        model=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


        logger.info("Loading the Huggingface Models")
        return model

    except Exception as e:
        error_message=CustomException("Enable to loading the model",2)

        logger.error(str(error_message))

        return error_message