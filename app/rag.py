from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def load_vectorstore():
    return FAISS.load_local("vectorstore/faiss_index", embedding)

def retrieve_context(query):
    db = load_vectorstore()
    docs = db.similarity_search(query, k=3)
    return "\n".join([doc.page_content for doc in docs])