import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL of the HIV page
url = "https://sw.wikipedia.org/wiki/Maziwa_ya_mama"

# Send GET request
res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")

# Collect all paragraph elements
paragraphs = soup.find_all("p")

# Extract text and store in list
data = []
for p in paragraphs:
    text = p.get_text(strip=True)
    if text:  # skip empty lines
        data.append({"Paragraph": text})

# Create DataFrame and save to Excel (new filename here 👇)
df = pd.DataFrame(data)
df.to_excel("maziwa.xlsx", index=False)

print("✅ Successfully saved HIV content to hiv_content.xlsx")
