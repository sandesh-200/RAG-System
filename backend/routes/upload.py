import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException
from backend.core.config import UPLOAD_DIR, ALLOWED_EXTENSIONS

from backend.services.text_chunker import chunk_text

from backend.services.embedding_service import EmbeddingService

from backend.utils.text_extraction import (
    extract_text_from_pdf,
    extract_text_txt_md
)

from backend.utils.file_handle import save_upload_file

from backend.services.vector_store import store_chunks

router = APIRouter(prefix="/upload", tags=["Upload"])

embedding_service = EmbeddingService()

@router.post("/")
async def upload_file(file:UploadFile = File(...)):
    extension = file.filename.split(".")[-1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file type")
    
    file_path = await save_upload_file(file,UPLOAD_DIR)

    if extension == "pdf":
        extracted_text = extract_text_from_pdf(file_path)
    else:
        extracted_text = extract_text_txt_md(file_path)
    
    chunks = chunk_text(extracted_text)

    texts = [chunk["text"] for chunk in chunks]
    embeddings = embedding_service.embed_texts(texts)

    document_id = uuid.uuid4()

    store_chunks(
        document_id=document_id,
        chunks=chunks,
        embeddings=embeddings
    )

    print("========== INGESTION ==========")
    print(f"Document ID: {document_id}")
    print(f"Total chunks stored: {len(chunks)}")
    print(f"Embedding dimension: {len(embeddings[0])}")
    print("================================")

    return {
        "document_id": str(document_id),
        "filename": file.filename,
        "total_chunks": len(chunks),
        "embedding_model": "all-MiniLM-L6-v2",
        "embedding_dimension": len(embeddings[0]),
    }




