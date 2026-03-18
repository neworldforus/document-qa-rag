import json
import os


def ensure_directory_exists(path: str):
    """
    디렉토리가 없으면 생성한다.
    """
    os.makedirs(path, exist_ok=True)


def save_chunks_to_json(chunks, output_path: str):
    """
    chunk 리스트를 JSON 파일로 저장한다.
    """
    directory = os.path.dirname(output_path)
    if directory:
        ensure_directory_exists(directory)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)


def load_chunks_from_json(input_path: str):
    """
    JSON 파일에서 chunk 리스트를 불러온다.
    """
    with open(input_path, "r", encoding="utf-8") as f:
        return json.load(f)


def print_retrieved_chunks(chunks):
    """
    검색된 chunk들을 디버깅용으로 출력한다.
    """
    if not chunks:
        print("\n[검색된 chunk 없음]")
        return

    print("\n[검색된 chunk들]")
    for chunk in chunks:
        preview = chunk["text"][:300].replace("\n", " ")
        print(f"- Chunk ID: {chunk['chunk_id']} | Source: {chunk['source']}")
        print(f"  Preview: {preview}")
        print()