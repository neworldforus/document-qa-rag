import os

from openai import OpenAI
from pdf_loader import load_pdf_text
from text_chunker import chunk_text


def build_context(chunks, max_chunks=1):
    """
    현재는 단순 버전:
    첫 번째 chunk의 text만 context로 사용
    chunk는 dict 형태라고 가정:
    {
        "chunk_id": ...,
        "source": ...,
        "text": ...
    }
    """
    selected_chunks = chunks[:max_chunks]

    context_parts = []
    for chunk in selected_chunks:
        if isinstance(chunk, dict):
            context_parts.append(chunk.get("text", ""))
        else:
            context_parts.append(str(chunk))

    return "\n\n".join(context_parts)


def ask_openai_with_context(client, question, context):
    """
    OpenAI API에 context + question을 전달해서 답변 생성
    """
    instructions = (
        "당신은 문서 기반 질의응답 도우미입니다. "
        "반드시 제공된 context 안의 정보만 사용해서 답변하세요. "
        "context에 없는 내용은 추측하지 말고 "
        "'문서에서 해당 정보를 찾을 수 없습니다.'라고 답하세요. "
        "답변은 반드시 한국어로 하세요."
    )

    user_input = f"""
다음은 문서에서 추출한 context입니다.

[CONTEXT]
{context}

[QUESTION]
{question}

위 context만 근거로 답변하세요.
""".strip()

    response = client.responses.create(
        model="gpt-5.4",
        instructions=instructions,
        input=user_input,
    )

    return response.output_text


def main():
    pdf_path = "sample.pdf"

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("오류: OPENAI_API_KEY 환경변수가 설정되어 있지 않습니다.")
        print("현재 PowerShell 터미널에서 아래처럼 설정하세요:")
        print('$env:OPENAI_API_KEY="여기에_API키"')
        return

    client = OpenAI(api_key=api_key)

    try:
        # 1. PDF 읽기
        print("\n[1] PDF 읽는 중...")
        extracted_text = load_pdf_text(pdf_path)
        print(f"추출된 총 문자 수: {len(extracted_text)}")

        if not extracted_text.strip():
            print("오류: PDF에서 텍스트가 추출되지 않았습니다.")
            return

        # 2. Chunk 생성
        print("\n[2] Chunk 생성 중...")
        chunks = chunk_text(extracted_text)
        print(f"생성된 chunk 수: {len(chunks)}")

        if not chunks:
            print("오류: chunk가 생성되지 않았습니다.")
            return

        # 3. 텍스트 일부 확인
        print("\n[텍스트 앞부분]\n")
        print(extracted_text[:500])

        print("\n[첫 번째 chunk]\n")
        print(chunks[0])

        # 4. context 구성
        context = build_context(chunks, max_chunks=1)

        print("\n[현재 context]\n")
        print(context)

        # 5. 질의응답 시작
        print("\n[3] 질의응답 시작 (종료: exit)\n")

        while True:
            question = input("질문: ").strip()

            if question.lower() == "exit":
                print("프로그램을 종료합니다.")
                break

            if not question:
                print("질문을 입력해주세요.")
                continue

            try:
                answer = ask_openai_with_context(client, question, context)
                print("\n[답변]")
                print(answer)
                print()

            except Exception as e:
                print(f"\nOpenAI API 호출 중 오류가 발생했습니다: {e}\n")

    except FileNotFoundError:
        print(f"오류: '{pdf_path}' 파일을 찾을 수 없습니다.")
    except Exception as e:
        print(f"예상치 못한 오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()