import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

all_data = []

# Loop through 1–20 pages (adjust as needed)
for page in range(1, 21):
    url = f"https://www.jamiiforums.com/threads/adhabu-ya-viboko-imekuwa-unyanyasaji-kwa-wanafunzi-tanzania.763715/{page}/"
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to load page {page}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text.strip()
        author = quote.find("small", class_="author").text.strip()
        all_data.append({"Quote": text, "Author": author})

    print(f"Page {page} scraped.")
    time.sleep(1)  # Delay to avoid being blocked

# Convert to Excel
df = pd.DataFrame(all_data)
df.to_excel("gg.xlsx", index=False)
print("✅ Data saved to 'gg.xlsx'")
