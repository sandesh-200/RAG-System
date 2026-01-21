from typing import List, Dict

def build_rag_prompt(chunks: List[Dict], question: str) -> str:
    """
    Builds a strict, context-grounded prompt for RAG.
    """

    context_blocks = []

    for idx, chunk in enumerate(chunks, start=1):
        context_blocks.append(
            f"[Chunk {idx}]\n{chunk['text']}"
        )

    context_text = "\n\n".join(context_blocks)

    prompt = f"""
You are a helpful assistant.
Answer ONLY using the context below.
If the answer is not present in the context, say "I don't know".

Context:
{context_text}

Question:
{question}

Answer:
""".strip()

    return prompt
