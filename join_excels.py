import pandas as pd

df1 = pd.read_excel("hiv_facts.xlsx")
df2 = pd.read_excel("fab.xlsx")

combined = pd.concat([df1, df2], ignore_index=True)

combined.to_excel("combined_output.xlsx", index=False)

print("✅ Combined successfully into combined_output.xlsx")

