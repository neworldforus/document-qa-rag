from openai import OpenAI

from retriever import retrieve_relevant_chunks
from prompt_builder import build_rag_prompt


client = OpenAI()


def answer_question_with_rag(query: str, chunks, model: str = "gpt-4.1-mini", top_k: int = 3):
    """
    RAG 방식으로 질문에 답변한다.
    1) 관련 chunk 검색
    2) 프롬프트 구성
    3) OpenAI 호출
    4) 답변 반환
    """
    retrieved_chunks = retrieve_relevant_chunks(query, chunks, top_k=top_k)

    if not retrieved_chunks:
        return {
            "answer": "문서에서 관련 정보를 찾을 수 없습니다.",
            "retrieved_chunks": []
        }

    prompt = build_rag_prompt(query, retrieved_chunks)

    response = client.responses.create(
        model=model,
        input=prompt
    )

    answer_text = response.output_text

    return {
        "answer": answer_text,
        "retrieved_chunks": retrieved_chunks
    }