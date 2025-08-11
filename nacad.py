import pandas as pd

# Load both Excel files
df1 = pd.read_excel("yoo.xlsx")
df2 = pd.read_excel("yt.xlsx")

# Combine them vertically
combined = pd.concat([df1, df2], ignore_index=True)

# Save to new file
combined.to_excel("leo.xlsx", index=False)

print("✅ Files combined into leo.xlsx")
