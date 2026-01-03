import os
import io
import pdfminer.layout
import pdfminer.pdfpage
from pdfminer.converter import TextConverter
from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
from pdfminer.pdfpage import PDFPage
from docx import Document

def read_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        resource_manager = PDFResourceManager()
        fake_file_handle = io.StringIO()
        converter = TextConverter(resource_manager, fake_file_handle, laparams=pdfminer.layout.LAParams())
        interpreter = PDFPageInterpreter(resource_manager, converter)
        
        for page in PDFPage.get_pages(file, check_extractable=True):
            interpreter.process_page(page)
            text += fake_file_handle.getvalue()

        converter.close()
        fake_file_handle.close()
        
    return text

def read_docx(file_path):
    doc = Document(file_path)
    text = []
    for para in doc.paragraphs:
        text.append(para.text)
    return "\n".join(text)

def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def process_uploaded_file(file_path, filename):
    content = ""
    if filename.endswith('.pdf'):
        content = read_pdf(file_path)
    elif filename.endswith('.docx'):
        content = read_docx(file_path)
    elif filename.endswith('.txt'):
        content = read_txt(file_path)
    
    return content.replace("\n", " ")
