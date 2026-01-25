import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    MONGO_URI = os.getenv("MONGO_URI")
    
    # Model Settings
    EMBEDDING_MODEL = "text-embedding-004"
    CHAT_MODEL = "gemini-2.5-flash-lite"
    
    # DB Settings
    DB_NAME = "sample_mflix"
    COLLECTION_NAME = "ragpdf_gemini"
    INDEX_NAME = "vector_index_gemini"
    VECTOR_DIMENSIONS = 768