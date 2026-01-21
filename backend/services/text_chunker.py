from typing import List, Dict

def chunk_text(
    text: str,
    chunk_size: int = 600,
    overlap: int = 100,
) -> List[Dict]:
    chunks = []
    start = 0
    chunk_id = 1
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk_text = text[start:end]

        chunks.append({
            "chunk_id": chunk_id,
            "text": chunk_text.strip(),
        })

        chunk_id += 1
        start += chunk_size - overlap

    return chunks
