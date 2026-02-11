from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

def create_vector_db(chunks):
    """
    Embeds text chunks using a local HuggingFace model 
    and stores them in a FAISS vector DB.
    """
    # This model runs locally (Free)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    vector_store = FAISS.from_documents(chunks, embeddings)
    return vector_store