import requests
from bs4 import BeautifulSoup
import pandas as pd

# 🔁 CHANGE THESE ONLY
url = "https://www.jamiiforums.com/threads/adhabu-ya-viboko-imekuwa-unyanyasaji-kwa-wanafunzi-tanzania.763715/"       # The webpage URL you want to scrape
filename = "viboko.xlsx"              # Excel filename to save the data

# Set headers to mimic a browser
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Fetch the webpage
response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract all paragraph (<p>) tags
    paragraphs = [p.text.strip() for p in soup.find_all("p") if p.text.strip()]

    # Save to Excel — one paragraph per row
    df = pd.DataFrame(paragraphs, columns=["Paragraph"])
    df.to_excel(filename, index=False)

    print(f"✅ Saved {len(paragraphs)} paragraphs to {filename}")
else:
    print("❌ Failed to fetch the page. Status code:", response.status_code)
