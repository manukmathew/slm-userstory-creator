from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.document_loaders import TextLoader
import os

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

docs = []
data_path = "data/documents"

for file in os.listdir(data_path):
    if file.endswith(".txt"):
        loader = TextLoader(os.path.join(data_path, file))
        docs.extend(loader.load())

db = FAISS.from_documents(docs, embedding)
db.save_local("vectorstore/faiss_index")

print("Vector DB created!")