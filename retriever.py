import re
from collections import Counter


def tokenize(text: str):
    """
    텍스트를 소문자 기준의 단어 리스트로 분리한다.
    영문/숫자/밑줄 기준으로 토큰화한다.
    """
    return re.findall(r"\w+", text.lower())


def score_chunk(query: str, chunk_text: str) -> int:
    """
    query와 chunk 간의 단어 겹침 정도를 점수화한다.
    단순 겹침 수보다 빈도도 일부 반영하기 위해 Counter 사용.
    """
    query_tokens = tokenize(query)
    chunk_tokens = tokenize(chunk_text)

    if not query_tokens or not chunk_tokens:
        return 0

    query_counter = Counter(query_tokens)
    chunk_counter = Counter(chunk_tokens)

    score = 0
    for token, q_count in query_counter.items():
        if token in chunk_counter:
            score += min(q_count, chunk_counter[token])

    return score


def retrieve_relevant_chunks(query: str, chunks, top_k: int = 3):
    """
    질문과 가장 관련 있는 상위 top_k chunk를 반환한다.
    점수가 0보다 큰 chunk만 포함한다.
    """
    scored = []

    for chunk in chunks:
        score = score_chunk(query, chunk["text"])
        scored.append({
            "chunk": chunk,
            "score": score
        })

    scored.sort(key=lambda x: x["score"], reverse=True)

    top_chunks = []
    for item in scored:
        if item["score"] > 0:
            top_chunks.append(item["chunk"])
        if len(top_chunks) >= top_k:
            break

    return top_chunks