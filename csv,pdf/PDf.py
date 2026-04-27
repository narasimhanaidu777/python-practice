# from reportlab.platypus import SimpleDocTemplate, Paragraph
# from reportlab.lib.styles import getSampleStyleSheet

# doc = SimpleDocTemplate("output.pdf")
# styles = getSampleStyleSheet()

# content = []
# content.append(Paragraph("Hello, this is a PDF file", styles["Normal"]))

# doc.build(content)

# from PyPDF2 import PdfReader

# reader = PdfReader("sample.pdf")
# print(len(reader.pages))   # number of pages

# page = reader.pages[0]
# text = page.extract_text()
# print(text)

# from PyPDF2 import PdfMerger

# merger = PdfMerger()
# merger.append("file1.pdf")
# merger.append("file2.pdf")

# merger.write("merged.pdf")
# merger.close()

from PyPDF2 import PdfReader, PdfWriter

reader = PdfReader("sample.pdf")

for i, page in enumerate(reader.pages):
    writer = PdfWriter()
    writer.add_page(page)

    with open(f"page_{i+1}.pdf", "wb") as output:
        writer.write(output)

