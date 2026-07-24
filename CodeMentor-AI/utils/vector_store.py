import os

from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

# Load environment variables
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Folder where ChromaDB will be storedfrom langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


class VectorStore:

    def __init__(self):

        self.embedding = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.persist_directory = "chroma_db"

    def create_vector_db(self, chunks):

        vectordb = Chroma.from_documents(
            documents=chunks,
            embedding=self.embedding,
            persist_directory=self.persist_directory,
        )

        return vectordb

    def load_vector_db(self):

        vectordb = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embedding,
        )

        return vectordb
CHROMA_PATH = "chroma_db"

# Embedding Model
embedding_model = OpenAIEmbeddings(
    api_key=OPENAI_API_KEY,
    model="text-embedding-3-small"
)


def create_vector_store(documents):
    """
    Creates a new Chroma vector database.
    """

    vector_db = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory=CHROMA_PATH
    )

    return vector_db


def load_vector_store():
    """
    Loads an existing Chroma database.
    """

    vector_db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_model
    )

    return vector_db