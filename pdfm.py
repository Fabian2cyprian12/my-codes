import PyPDF2
import openpyxl

def pdf_to_excel_sentences(pdf_path, excel_path):
    # Read PDF
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + " "

    # Split into sentences using fullstop
    sentences = [s.strip() for s in text.split('.') if s.strip()]

    # Create Excel workbook and write sentences
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "PDF Sentences"

    for i, sentence in enumerate(sentences, start=1):
        sheet.cell(row=i, column=1).value = sentence + "."

    # Save Excel file
    workbook.save(excel_path)
    print(f"Done! Excel file saved to: {excel_path}")

# Example usage
pdf_to_excel_sentences("example.pdf", "output.xlsx")
