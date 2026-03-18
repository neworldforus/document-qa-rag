from pypdf import PdfReader


def load_pdf_text(pdf_path: str) -> str:
    """
    PDF 파일에서 전체 텍스트를 추출하여 하나의 문자열로 반환한다.
    """
    reader = PdfReader(pdf_path)

    full_text = []

    for i, page in enumerate(reader.pages):
        page_text = page.extract_text()

        if page_text:
            full_text.append(f"\n--- Page {i + 1} ---\n")
            full_text.append(page_text)

    return "\n".join(full_text)