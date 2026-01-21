from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid
from sqlalchemy.sql import text
from backend.core.database import SessionLocal
from backend.services.embedding_service import EmbeddingService
from backend.services.retrieval_service import retrieve_similar_chunks
from backend.services.prompt_service import build_rag_prompt
from backend.services.llm_service import generate_answer

router = APIRouter(prefix="/query", tags=["Query"])

embedding_service = EmbeddingService()


class QueryRequest(BaseModel):
    document_id: uuid.UUID
    question: str


def keyword_fallback(document_id: uuid.UUID, query: str, limit: int = 3) -> list:
    """Simple keyword matching for very short queries when vector search fails."""
    session = SessionLocal()
    try:
        query_words = query.lower().split()
        
        if not query_words:
            return []
        
        conditions = []
        params = {"document_id": str(document_id)}
        
        for i, word in enumerate(query_words[:3]):
            param_name = f"word_{i}"
            conditions.append(f"chunk_text ILIKE :{param_name}")
            params[param_name] = f"%{word}%"
        
        where_clause = " OR ".join(conditions)
        
        results = session.execute(
            text(f"""
                SELECT chunk_text 
                FROM document_chunks 
                WHERE document_id = :document_id 
                AND ({where_clause})
                LIMIT {limit}
            """),
            params
        ).fetchall()
        
        return [
            {
                "text": r.chunk_text,
                "distance": 0.5, 
                "rank": i + 1,
                "source": "keyword_fallback"
            }
            for i, r in enumerate(results)
        ]
        
    except Exception:
        return []
    finally:
        session.close()


def expand_short_query(question: str) -> list:
    """Generate query variations for short queries."""
    question_lower = question.lower()
    variations = [question]
    
    # Add contextual variations
    if not question_lower.startswith("what is"):
        variations.append(f"what is {question}")
    if not question_lower.startswith("explain"):
        variations.append(f"explain {question}")
    if "definition" not in question_lower:
        variations.append(f"definition of {question}")
        variations.append(f"{question} definition")
    if not question_lower.startswith("how does"):
        variations.append(f"how does {question} work")
    
    seen = set()
    unique_variations = []
    for var in variations:
        if var not in seen:
            seen.add(var)
            unique_variations.append(var)
    
    return unique_variations[:5] 


# @router.post("/")
# def query_document(payload: QueryRequest):
#     """Query a document using vector similarity search with fallback strategies."""
#     question = payload.question.strip()
#     word_count = len(question.split())
    
#     if word_count <= 4:
#         query_variations = expand_short_query(question)
#         all_embeddings = embedding_service.embed_texts(query_variations)
        
#         all_chunks = []
#         for emb in all_embeddings:
#             chunks = retrieve_similar_chunks(
#                 document_id=payload.document_id,
#                 query_embedding=emb,
#                 query_text=question,
#                 top_k=2,
#                 base_similarity_threshold=0.4,
#             )
#             all_chunks.extend(chunks)
        
#         unique_chunks = {}
#         for chunk in all_chunks:
#             if chunk["text"] not in unique_chunks:
#                 unique_chunks[chunk["text"]] = chunk
#             elif chunk["distance"] < unique_chunks[chunk["text"]]["distance"]:
#                 unique_chunks[chunk["text"]] = chunk
        
#         chunks = list(unique_chunks.values())
#         chunks.sort(key=lambda x: x["distance"])
    
#     else:
#         query_embedding = embedding_service.embed_texts([question])[0]
#         chunks = retrieve_similar_chunks(
#             document_id=payload.document_id,
#             query_embedding=query_embedding,
#             query_text=question,
#             top_k=5,
#             base_similarity_threshold=0.3,
#         )
    
#     if not chunks and word_count <= 3:
#         keyword_chunks = keyword_fallback(
#             document_id=payload.document_id,
#             query=question,
#             limit=3
#         )
        
#         if keyword_chunks:
#             return {
#                 "query": question,
#                 "document_id": str(payload.document_id),
#                 "matched_chunks": keyword_chunks,
#                 "total_matches": len(keyword_chunks),
#                 "search_method": "keyword_fallback",
#             }
    
#     if not chunks:
#         return {
#             "answer": "I don't know.",
#             "reason": "No sufficiently relevant context found.",
#             "query": question,
#             "document_id": str(payload.document_id),
#         }
    
#     return {
#         "query": question,
#         "document_id": str(payload.document_id),
#         "matched_chunks": chunks[:5], 
#         "total_matches": len(chunks),
#     }


@router.post("")
def query_document(payload: QueryRequest):
    """Query a document using vector similarity search with fallback strategies."""
    question = payload.question.strip()
    word_count = len(question.split())

    # ---------- SHORT QUERY HANDLING ----------
    if word_count <= 4:
        query_variations = expand_short_query(question)
        all_embeddings = embedding_service.embed_texts(query_variations)

        all_chunks = []
        for emb in all_embeddings:
            chunks = retrieve_similar_chunks(
                document_id=payload.document_id,
                query_embedding=emb,
                query_text=question,
                top_k=2,
                base_similarity_threshold=0.4,
            )
            all_chunks.extend(chunks)

        unique_chunks = {}
        for chunk in all_chunks:
            if chunk["text"] not in unique_chunks:
                unique_chunks[chunk["text"]] = chunk
            elif chunk["distance"] < unique_chunks[chunk["text"]]["distance"]:
                unique_chunks[chunk["text"]] = chunk

        chunks = list(unique_chunks.values())
        chunks.sort(key=lambda x: x["distance"])

    # ---------- NORMAL QUERY ----------
    else:
        query_embedding = embedding_service.embed_texts([question])[0]
        chunks = retrieve_similar_chunks(
            document_id=payload.document_id,
            query_embedding=query_embedding,
            query_text=question,
            top_k=5,
            base_similarity_threshold=0.3,
        )

    # ---------- KEYWORD FALLBACK ----------
    if not chunks and word_count <= 3:
        keyword_chunks = keyword_fallback(
            document_id=payload.document_id,
            query=question,
            limit=3
        )

        if keyword_chunks:
            return {
                "query": question,
                "document_id": str(payload.document_id),
                "matched_chunks": keyword_chunks,
                "total_matches": len(keyword_chunks),
                "search_method": "keyword_fallback",
            }

    # ---------- NO CONTEXT → SAFE EXIT ----------
    if not chunks:
        return {
            "answer": "I don't know.",
            "reason": "No sufficiently relevant context found.",
            "query": question,
            "document_id": str(payload.document_id),
        }

    # ---------- BUILD PROMPT ----------
    prompt = build_rag_prompt(
        chunks=chunks[:5],
        question=question
    )

    # ---------- CALL GEMINI ----------
    answer = generate_answer(prompt)

    # ---------- FINAL RESPONSE ----------
    return {
        "query": question,
        "document_id": str(payload.document_id),
        "answer": answer,
        "matched_chunks": chunks[:5],   # keep for debugging / UI
        "total_matches": len(chunks),
        "search_method": "vector_search",
    }
