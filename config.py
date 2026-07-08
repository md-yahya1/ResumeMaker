import os

from dotenv import load_dotenv
from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEmbeddings,
    HuggingFaceEndpoint,
)
# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------
load_dotenv()

def _get_env(key: str) -> str:
    """Return the value of an environment variable or raise an error."""
    value = os.getenv(key)

    if not value:
        raise ValueError(f"Missing required environment variable: {key}")

    return value

# --------------------------------------------------
# Configuration
# --------------------------------------------------
HF_TOKEN = _get_env("HUGGINGFACEHUB_API_TOKEN")
MODEL_ID = _get_env("MODEL_ID")

TEMPERATURE = float(os.getenv("TEMPERATURE", "0.2"))
MAX_NEW_TOKENS = int(os.getenv("MAX_NEW_TOKENS", "2048"))

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
)
CHROMA_DB_PATH = os.getenv(
    "CHROMA_DB_PATH",
    "./data/chroma_db",
)
# --------------------------------------------------
# LLM
# --------------------------------------------------

def get_llm() -> ChatHuggingFace:
    """
    Returns a configured Hugging Face chat model.
    """

    endpoint = HuggingFaceEndpoint(
        repo_id=MODEL_ID,
        huggingfacehub_api_token=HF_TOKEN,
        temperature=TEMPERATURE,
        max_new_tokens=MAX_NEW_TOKENS,
    )

    return ChatHuggingFace(llm=endpoint)

def get_embedding_model() -> HuggingFaceEmbeddings:
    """
    Returns the embedding model used by ChromaDB.
    """
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
    )
