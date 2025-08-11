import requests
import certifi
from bs4 import BeautifulSoup
import pandas as pd

# Target URL
url = "https://www.apollohospitals.com/sw/diseases-and-conditions/acquired-immunodeficiency-syndrome-aids"

# Make a secure GET request using certifi
response = requests.get(url, verify=certifi.where())

# Check if request was successful
if response.status_code == 200:
    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract all visible paragraph texts
    paragraphs = soup.find_all("p")
    data = []
    for p in paragraphs:
        text = p.get_text(strip=True)
        if text:
            data.append({"Paragraph": text})

    # Save to Excel
    df = pd.DataFrame(data)
    df.to_excel("vh.xlsx", index=False)

    print("✅ Successfully saved content to vh.xlsx")
else:
    print(f"❌ Failed to fetch the webpage. Status Code: {response.status_code}")
