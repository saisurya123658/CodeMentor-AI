from utils.pdf_loader import PDFLoader
from utils.vector_store import VectorStore


def main():

    print("Loading PDFs...")

    loader = PDFLoader()

    documents = loader.load_documents()

    print(f"Loaded {len(documents)} pages.")

    chunks = loader.split_documents(documents)

    print(f"Created {len(chunks)} chunks.")

    print("Creating Vector Database...")

    vector_store = VectorStore()

    vector_store.create_vector_db(chunks)

    print("Vector Database Created Successfully!")


if __name__ == "__main__":
    main()