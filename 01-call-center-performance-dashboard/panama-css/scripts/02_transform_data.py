from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parents[1]

input_file = base_dir / "data" / "raw" / "dnasa_2019.csv"
output_file = base_dir / "data" / "processed" / "call_center_panama_2019.csv"

df = pd.read_csv(input_file, sep=";", encoding="latin-1")
df.columns = df.columns.str.strip()

meses = {
    "ene": 1, "feb": 2, "mar": 3, "abr": 4,
    "may": 5, "jun": 6, "jul": 7, "ago": 8,
    "sep": 9, "oct": 10, "nov": 11, "dic": 12
}

df["Fecha"] = pd.to_datetime({
    "year": df["Año"],
    "month": df["Mes"].str.lower().map(meses),
    "day": 1
})

df["AHT_Segundos"] = (
    pd.to_timedelta(df["AHT"])
    .dt.total_seconds()
    .astype("Int64")
)

df["NDS_Decimal"] = (
    df["NDS"]
    .str.replace("%", "", regex=False)
    .astype(float)
    / 100
)

df["Diferencia_Llamadas"] = (
    df["Llamadas_Ofrecidas"]
    - df["Llamadas_Contestadas"]
    - df["Llamadas_Abandonadas"]
)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("ETL completado correctamente")
print("Archivo generado:", output_file)
print("Dimensiones:", df.shape)
print(df[["Fecha", "AHT_Segundos", "NDS_Decimal"]].head())