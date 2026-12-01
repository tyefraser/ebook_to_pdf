import pypandoc
import pdfkit

def epub_to_pdf_v2(epub_path, pdf_path):
    # Convert EPUB to HTML using Pandoc
    html_path = epub_path.replace('.epub', '.html')
    pypandoc.convert_file(epub_path, 'html', outputfile=html_path, extra_args=['--standalone'])

    # Convert HTML to PDF using pdfkit
    pdfkit.from_file(html_path, pdf_path)

    print(f'Conversion complete: {pdf_path}')
