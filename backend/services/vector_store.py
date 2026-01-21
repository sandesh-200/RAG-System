from sqlalchemy import text
from backend.core.database import SessionLocal
from typing import List
import uuid
import numpy as np

def store_chunks(document_id:uuid.UUID, chunks:List[dict], embeddings:List[List[float]]):
    session = SessionLocal()
    
    try:
        for chunk, embedding in zip(chunks, embeddings):
            if not isinstance(embedding, list):
                embedding = embedding.tolist() if hasattr(embedding, 'tolist') else list(embedding)
            
            session.execute(
                text("""
                    INSERT INTO document_chunks (document_id, chunk_text, embedding)
                    VALUES (:document_id, :chunk_text, CAST(:embedding AS vector))
                """),
                {
                    "document_id": str(document_id),
                    "chunk_text": chunk["text"],
                    "embedding": embedding 
                }
            )
        
        session.commit()
    except Exception as e:
        print(f"ERROR storing chunks: {e}")
        session.rollback()
        raise
    finally:
        session.close()