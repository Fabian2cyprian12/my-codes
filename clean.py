import pandas as pd

# Read the Excel file with no headers (all data in one column)
df = pd.read_excel('wezombie.xlsx', header=None)

print("Total rows before cleaning:", len(df))

min_length = 120  # minimum characters required

# Keep only rows where the text length in column 0 is >= 70
df_cleaned = df[df[0].apply(lambda x: isinstance(x, str) and len(x.strip()) >= min_length)]

print("Total rows after cleaning:", len(df_cleaned))

# Save the cleaned data to a new Excel file
df_cleaned.to_excel('wezombiee.xlsx', index=False, header=False) 
