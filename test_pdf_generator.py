# test_pdf_generator.py

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def generate_long_pdf(filename="long_sample.pdf", num_pages=60):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    sample_text = """
Artificial Intelligence (AI) is transforming industries worldwide.
It enables automation, improves decision-making, and enhances productivity.

Machine learning, a subset of AI, allows systems to learn from data without explicit programming.
Deep learning further advances this by using neural networks with multiple layers.

Organizations are increasingly adopting AI to gain competitive advantages.
Applications include natural language processing, computer vision, and predictive analytics.

Despite its benefits, AI also raises ethical concerns such as bias, privacy, and accountability.
Therefore, responsible AI development is critical.

""" * 3  # 텍스트 반복해서 길게 만듦

    for page in range(num_pages):
        y = height - 50

        for line in sample_text.split("\n"):
            c.drawString(50, y, line)
            y -= 15

            if y < 50:
                break

        c.drawString(50, 30, f"Page {page+1}")
        c.showPage()

    c.save()
    print(f"{filename} 생성 완료 ({num_pages} pages)")


if __name__ == "__main__":
    generate_long_pdf()