# Flipkart\config3.py
#------------------------------
# This code is responsible for loading the environment variables from the .env file

from dotenv import load_dotenv
load_dotenv()
import os
class Config:
    # ASTRA_DB_API_ENDPOINT
    ASTRA_DB_API_ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
    # ASTRA_DB_APPLICATION_TOKEN
    ASTRA_DB_APPLICATION_TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
    # ASTRA_DB_KEYSPACE
    ASTRA_DB_KEYSPACE = os.getenv("ASTRA_DB_KEYSPACE")
    # GROQ_API_KEY
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    # embedding model from HuggingFace
    EMBEDDING_MODEL = "BAAI/bge-base-en-v1.5"
    # RAG model/LLM from Groq
    RAG_MODEL = "llama-3.1-8b-instant"