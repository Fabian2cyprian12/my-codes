import pandas as pd

# List of your file names
files = [
    "hiv_facts.xlsx",
    "fab.xlsx",
    "file3.xlsx",
    "file4.xlsx",
    "file5.xlsx"
]

# Read and store all DataFrames
dfs = [pd.read_excel(file) for file in files]

# Combine them
combined = pd.concat(dfs, ignore_index=True)

# Save to Excel
combined.to_excel("combined_output.xlsx", index=False)

print("✅ Combined successfully into combined_output.xlsx")
