from sqlalchemy.sql import text
from backend.core.database import SessionLocal
from typing import List
import uuid
import logging

logger = logging.getLogger(__name__)


def adaptive_threshold(query: str, base_threshold: float = 0.6) -> float:
    """Calculate adaptive threshold based on query length."""
    word_count = len(query.split())
    
    if word_count == 1:
        return 0.65
    elif word_count == 2:
        return 0.55
    elif word_count == 3:
        return 0.5
    elif word_count <= 6:
        return 0.4
    else:
        return 0.3


def retrieve_similar_chunks(
    document_id: uuid.UUID,
    query_embedding: List[float],
    top_k: int = 5,
    base_similarity_threshold: float = 0.6,
    query_text: str = "",
) -> List[dict]:
    """
    Retrieve document chunks similar to the query embedding using cosine distance.
    """
    session = SessionLocal()

    try:
        # Calculate adaptive threshold
        if query_text:
            similarity_threshold = adaptive_threshold(query_text, base_similarity_threshold)
        else:
            similarity_threshold = base_similarity_threshold

        logger.debug(f"Retrieving chunks with threshold: {similarity_threshold}")

        # Execute query
        results = session.execute(
            text("""
                SELECT
                    chunk_text,
                    embedding <=> CAST(:query_embedding AS vector) AS distance
                FROM document_chunks
                WHERE document_id = :document_id
                ORDER BY distance
                LIMIT :top_k
            """),
            {
                "query_embedding": query_embedding,
                "document_id": str(document_id),
                "top_k": top_k,
            }
        ).fetchall()
        
        # Filter and format results
        relevant_chunks = []
        for i, row in enumerate(results):
            distance = float(row.distance)
            
            if distance <= similarity_threshold:
                relevant_chunks.append({
                    "text": row.chunk_text,
                    "distance": distance,
                    "rank": i + 1,
                })

        logger.info(f"Retrieved {len(relevant_chunks)} relevant chunks out of {len(results)} candidates")
        return relevant_chunks

    except Exception as e:
        logger.error(f"Error retrieving chunks: {e}")
        raise
    finally:
        session.close()