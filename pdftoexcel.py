import pytesseract
from pdf2image import convert_from_path
import openpyxl
import os

# ✅ Path to installed Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_pdf_to_excel(pdf_path, excel_path):
    print("🔄 Converting PDF pages to images...")
    # Poppler path not needed because it's in PATH
    images = convert_from_path(pdf_path)

    print("🔍 Extracting text using OCR...")
    text = ""
    for img in images:
        text += pytesseract.image_to_string(img) + " "

    # Split text into sentences by full stop
    sentences = [s.strip() for s in text.split('.') if s.strip()]

    print(f"📝 Writing {len(sentences)} sentences to Excel...")
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "OCR Sentences"

    for i, sentence in enumerate(sentences, start=1):
        sheet.cell(row=i, column=1).value = sentence + "."

    workbook.save(excel_path)
    print(f"✅ Done! Excel file saved to: {excel_path}")

if __name__ == "__main__":
    pdf_file = "MW.pdf"     # Input PDF name
    output_file = "MW.xlsx" # Output Excel name
    ocr_pdf_to_excel(pdf_file, output_file)
