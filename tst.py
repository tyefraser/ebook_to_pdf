import subprocess
import os

def convert_mobi_to_pdf(mobi_file, output_dir):
    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Define the output PDF file path
    pdf_file = os.path.join(output_dir, os.path.splitext(os.path.basename(mobi_file))[0] + '.pdf')
    
    # Full path to ebook-convert
    calibre_path = r"C:\Program Files\Calibre2\ebook-convert.exe"
    
    # Construct the command to convert the .mobi file to .pdf
    command = [calibre_path, mobi_file, pdf_file]
    
    # Execute the command
    subprocess.run(command, check=True)
    
    return pdf_file
