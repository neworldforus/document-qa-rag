# summarizer.py

import os
from typing import List
from concurrent.futures import ThreadPoolExecutor, as_completed

from dotenv import load_dotenv
from openai import OpenAI

from config import MAX_WORKERS

load_dotenv()

MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def summarize_text_chunk(chunk: str, idx: int, total: int) -> str:
    prompt = f"""
다음은 문서의 일부입니다. 전체 문서 중 {idx}/{total} 번째 청크입니다.

요약 지침:
- 핵심 내용을 유지할 것
- 중복 표현은 줄일 것
- 중요한 이름, 수치, 날짜, 결론은 가능하면 유지할 것
- 출력은 한국어로 할 것

[문서 청크 시작]
{chunk}
[문서 청크 끝]
"""

    response = client.responses.create(
        model=MODEL_NAME,
        input=prompt
    )

    return response.output_text.strip()


def combine_summaries(summaries: List[str]) -> str:
    joined = "\n\n".join(
        [f"[Chunk {i+1} Summary]\n{summary}" for i, summary in enumerate(summaries)]
    )

    prompt = f"""
아래는 긴 문서를 여러 청크로 나누어 요약한 결과입니다.
이들을 바탕으로 전체 문서의 최종 통합 요약을 작성하세요.

지침:
- 중복 제거
- 문서 흐름이 자연스럽게 보이도록 정리
- 핵심 주장, 주요 내용, 결론 포함
- 출력은 한국어로 작성

[청크 요약 시작]
{joined}
[청크 요약 끝]
"""

    response = client.responses.create(
        model=MODEL_NAME,
        input=prompt
    )

    return response.output_text.strip()


def summarize_long_text(chunks: List[str]) -> dict:
    total = len(chunks)

    if total == 0:
        return {
            "chunk_summaries": [],
            "final_summary": "입력 텍스트가 비어 있습니다."
        }

    def process_chunk(i: int, chunk: str):
        print(f"[{i}/{total}] chunk 요약 시작")
        summary = summarize_text_chunk(chunk, i, total)
        print(f"[{i}/{total}] 완료")
        return i, summary

    results = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = [
            executor.submit(process_chunk, i, chunk)
            for i, chunk in enumerate(chunks, start=1)
        ]

        for future in as_completed(futures):
            results.append(future.result())

    results.sort(key=lambda x: x[0])
    chunk_summaries = [summary for _, summary in results]

    print("최종 요약 생성 중...")
    final_summary = combine_summaries(chunk_summaries)

    return {
        "chunk_summaries": chunk_summaries,
        "final_summary": final_summary
    }