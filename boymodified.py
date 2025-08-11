import pandas as pd

# Load data from ABOY5.xlsx
df = pd.read_excel("ABOY5.xlsx")

# Save to boy5.xlsx starting at column C
df.to_excel("boy5.xlsx", index=False, startcol=2)

print("✅ Saved as boy5.xlsx with data starting at column C")

