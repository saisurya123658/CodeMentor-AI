from langchain_ollama import ChatOllama
from utils.vector_store import VectorStore


class MentorAI:
    def __init__(self):
        self.llm = ChatOllama(
            model="gemma3:1b",
            temperature=0.3,
        )

        self.vector_db = VectorStore().load_vector_db()

    def ask(self, question):
        docs = self.vector_db.similarity_search(question, k=5)

        context = "\n\n".join(doc.page_content for doc in docs)

        prompt = f"""
You are CodeMentor AI.

Answer ONLY using the information in the context.

If the answer is not found in the context, reply:
"I don't have enough information in my knowledge base."

Context:
{context}

Question:
{question}
"""

        response = self.llm.invoke(prompt)

        return response.content