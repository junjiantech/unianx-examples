import chunk
import chromadb
from google import genai

google_client = genai.Client()
EMBEDDING_MODEL = "gemini-embedding-001"
LLM_MODEL = "gemini-2.5-flash"

# 向量数据库
chromadb_client = chromadb.PersistentClient(path="./chromadb_data")
chromadb_collection = chromadb_client.get_or_create_collection(name="expdata")

def embed(text: str, store: bool) -> list[float]:
    result = google_client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config= {
            "task_type": "RETRIEVAL_DOCUMENT" if store else "RETRIEVAL_QUERY"
        }
    )
    
    assert result.embeddings
    assert result.embeddings[0].values
    return result.embeddings[0].values

def create_db() -> None:
    for idx, c in enumerate(chunk.get_chunks()):
        embedding = embed(c, True)
        chromadb_collection.add(
            documents=c,
            ids=[str(idx)],
            embeddings=embedding
        )
        
def query_db(question: str) -> list[str]:
    question_embedding = embed(question, False)
    reuslt = chromadb_collection.query(
        query_embeddings=question_embedding,
        n_results=5
    )
    
    assert reuslt['documents']
    return reuslt['documents'][0]

def chat_response(prompt: str) -> str: 
    result = google_client.models.generate_content(
        model=LLM_MODEL,
        contents=prompt
    )
    
    return result.text