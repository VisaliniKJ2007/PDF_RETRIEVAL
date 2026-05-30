from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

pdf_file = "sample.pdf"

c = canvas.Canvas(pdf_file, pagesize=letter)

text = """
Artificial Intelligence is transforming industries.

Machine Learning is a subset of AI.

Deep Learning uses neural networks.

Natural Language Processing enables computers
to understand human language.

Retrieval Augmented Generation (RAG)
combines retrieval systems with LLMs.
"""

y = 750

for line in text.split("\n"):
    c.drawString(50, y, line)
    y -= 20

c.save()

print(f"{pdf_file} created successfully!")