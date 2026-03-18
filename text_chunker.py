def chunk_text(text: str, source: str = "unknown", chunk_size: int = 1000, overlap: int = 200):
    """
    긴 텍스트를 겹침(overlap)을 포함한 chunk들로 분할한다.

    반환 형식:
    [
        {
            "chunk_id": 0,
            "source": "data/sample.pdf",
            "text": "..."
        },
        ...
    ]
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if overlap < 0:
        raise ValueError("overlap must be >= 0")

    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []
    start = 0
    chunk_id = 0
    step = chunk_size - overlap

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append({
                "chunk_id": chunk_id,
                "source": source,
                "text": chunk
            })
            chunk_id += 1

        start += step

    return chunks