from utils.pdf_loader import PDFLoader

loader = PDFLoader()

documents = loader.load_documents()

print(f"Documents Loaded : {len(documents)}")

chunks = loader.split_documents(documents)

print(f"Chunks Created : {len(chunks)}")

print("-" * 50)

print(chunks[0].page_content[:500])