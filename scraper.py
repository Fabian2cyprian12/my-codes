import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://thechanzo.com/2024/03/17/kwa-nini-mzazi-anashauriwa-amnyonyeshe-mtoto-kwa-miaka-miwili/"

res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")

# Collect all visible <p> elements on the page
paragraphs = soup.find_all("p")

data = []
for p in paragraphs:
    text = p.get_text(strip=True)
    if text:  # skip empty lines
        data.append({"Paragraph": text})

# Save to Excel
df = pd.DataFrame(data)
df.to_excel("jF.xlsx", index=False)

print("✅ Successfully saved  content to jF .xlsx")
