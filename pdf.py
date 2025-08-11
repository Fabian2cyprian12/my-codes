import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
from urllib.parse import urljoin
import PyPDF2
from io import BytesIO

url = "https://www.ennonline.net/sites/default/files/Ops-Guidance-on-IFE_v3_Swahili.pdf"
res = requests.get(url)

print("Page status:", res.status_code)
print("Page length:", len(res.text))

soup = BeautifulSoup(res.text, "html.parser")

# Step 1: Scrape <p> tags
data = []
paragraphs = soup.find_all("p")
print("Found <p> tags:", len(paragraphs))

for p in paragraphs:
    text = p.get_text(strip=True)
    if text:
        data.append({"Source": "Web Page", "Content": text})

# Step 2: Find PDF links
pdf_links = []
for link in soup.find_all("a", href=True):
    href = link['href']
    if href.lower().endswith(".pdf"):
        full_url = urljoin(url, href)
        pdf_links.append(full_url)

print("PDF links found:", len(pdf_links))

# Step 3: Download and read PDFs
for full_url in pdf_links:
    try:
        response = requests.get(full_url)
        reader = PyPDF2.PdfReader(BytesIO(response.content))
        pdf_text = ""
        for page in reader.pages:
            if page.extract_text():
                pdf_text += page.extract_text()

        if pdf_text.strip():
            print(f"PDF text sample from {full_url[:50]}...:", pdf_text[:200])
            data.append({"Source": f"PDF: {os.path.basename(full_url)}", "Content": pdf_text.strip()})
        else:
            print(f"⚠️ No text extracted from {full_url}")
    except Exception as e:
        print(f"❌ Failed to extract PDF: {full_url} - Error: {e}")

# Step 4: Export to Excel
df = pd.DataFrame(data)
print("Rows to write to Excel:", len(df))
df.to_excel("zz.xlsx", index=False)

print("✅ Excel file created: zz.xlsx")
