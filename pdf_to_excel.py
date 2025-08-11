import pytesseract
from pdf2image import convert_from_path
import openpyxl

# ✅ Set path to the installed Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_pdf_to_excel(pdf_path, excel_path, poppler_path):
    print("🔄 Converting PDF pages to images...")
    # Pass poppler_path so pdf2image can find Poppler binaries
    images = convert_from_path(pdf_path, poppler_path=poppler_path)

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
    pdf_file = "hjy.pdf"  # Your PDF filename/path
    output_file = "hjy.xlsx"  # Output Excel filename/path
    poppler_bin_path = r"C:\Users\UNITECH\Downloads\Release-24.08.0-0\poppler-24.08.0\Library\bin"  # Your Poppler bin path

    ocr_pdf_to_excel(pdf_file, output_file, poppler_bin_path)
