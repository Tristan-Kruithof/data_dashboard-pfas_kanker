import sqlite3
import pandas as pd

# Incidentie df maken
incidentie_pad = "../data/2024 data.xlsx" # Pad naar data

df_incidentie = pd.read_excel(incidentie_pad, sheet_name="Platte lijst", header=9)
df_incidentie.columns = ["kankersoort", "jaar", "provincie", "incidentie", "teken"] # Column namen toevoegen (wat is teken? staat als NaN en in het excel bestand niks te vinden.

# Onnodige column teken weghalen
df_incidentie = df_incidentie.drop(columns=["teken"])
#print(df.head())

# Pfas df maken
pfas_pad = "../data/pdh_export.csv"
pfas_df = pd.read_csv(pfas_pad)

print(pfas_df.head())


db_name = "database.db"

conn = sqlite3.connect(db_name)
df_incidentie.to_sql("incidentie", conn, if_exists="replace", index=False)
#pfas_df.to_sql("incidentie", conn, if_exists="replace", index=False)

conn.close()
