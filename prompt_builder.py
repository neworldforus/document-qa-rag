def build_rag_prompt(query: str, retrieved_chunks) -> str:
    """
    검색된 chunk들을 기반으로 RAG 프롬프트를 구성한다.
    """
    context_blocks = []

    for chunk in retrieved_chunks:
        context_blocks.append(
            f"[Chunk {chunk['chunk_id']} | Source: {chunk['source']}]\n{chunk['text']}"
        )

    context_text = "\n\n".join(context_blocks)

    prompt = f"""
당신은 문서 기반 질의응답 시스템입니다.

반드시 아래 Context만 사용해서 답변하세요.
Context에 없는 내용은 추측하지 마세요.
정답을 찾을 수 없으면 반드시 다음과 같이 답하세요:
"문서에서 해당 정보를 찾을 수 없습니다."

답변은 한국어로 작성하세요.
가능하면 핵심 내용을 먼저 간단히 설명한 뒤, 필요한 경우 근거를 덧붙이세요.

Question:
{query}

Context:
{context_text}

Answer:
"""
    return prompt.strip()