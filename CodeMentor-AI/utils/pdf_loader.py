import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


class PDFLoader:

    def __init__(self, folder_path="knowledge"):
        self.folder_path = folder_path

    def load_documents(self):
        documents = []

        for file in os.listdir(self.folder_path):

            if file.endswith(".pdf"):

                pdf_path = os.path.join(self.folder_path, file)

                loader = PyPDFLoader(pdf_path)

                docs = loader.load()

                documents.extend(docs)

        return documents

    def split_documents(self, documents):

        splitter = RecursiveCharacterTextSplitter(

            chunk_size=1000,

            chunk_overlap=200,

            separators=["\n\n", "\n", ".", " ", ""]

        )

        chunks = splitter.split_documents(documents)

        return chunks