import pandas as pd
df = pd.read_csv("2025-09-25_-_Worker_and_Temporary_Worker.csv")
#print(df.head())
print(df.shape)
print(df.columns)
london_df = df[df["Town/City"].str.contains(r"\blondon\b", case=False, na=False)]
print(london_df.shape)
bath_df = df[df["Town/City"].str.contains(r"\bbath\b", case=False, na=False)]
print(bath_df.shape)
bath_software_df = bath_df[bath_df["Organisation Name"].str.contains("soft", case=False, na=False)]
print(bath_software_df.shape)
london_software = london_df[london_df["Organisation Name"].str.contains("soft", case=False, na=False)]
print(london_software.shape)