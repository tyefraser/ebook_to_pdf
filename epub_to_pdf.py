import ebooklib
from ebooklib import epub
from fpdf import FPDF
from bs4 import BeautifulSoup
import os


class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'EPUB to PDF Conversion', 0, 1, 'C')

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def epub_to_pdf(epub_path, pdf_path):
    book = epub.read_epub(epub_path)
    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
        soup = BeautifulSoup(item.get_body_content(), 'html.parser')
        text = soup.get_text()
        for line in text.split('\n'):
            try:
                pdf.multi_cell(0, 10, line.encode('latin-1', 'replace').decode('latin-1'))
            except UnicodeEncodeError as e:
                print(f"Encoding error: {e}")
    
    pdf.output(pdf_path, 'F')
