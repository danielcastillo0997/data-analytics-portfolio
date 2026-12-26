from pathlib import Path

import pandas as pd


# Leer el CSV generado por 02_transform_data.py
base_dir = Path(__file__).resolve().parents[1]
archivo = base_dir / "data" / "processed" / "call_center_panama_2019.csv"

df = pd.read_csv(archivo, encoding="utf-8-sig", parse_dates=["Fecha"])

# Validar que cada servicio tenga un registro por mes
if df.isna().any().any():
    raise ValueError("Hay campos vacíos en el CSV procesado.")

if df.duplicated(["Fecha", "Service Name"]).any():
    raise ValueError("Hay registros repetidos para un mismo mes y servicio.")

meses = pd.date_range("2019-01-01", periods=12, freq="MS")

if set(df["Fecha"]) != set(meses) or df["Service Name"].nunique() != 6 or len(df) != 72:
    raise ValueError("Se esperan seis servicios en cada mes de 2019.")

# Validar los conteos y las columnas transformadas
columnas = [
    "Llamadas_Ofrecidas",
    "Llamadas_Contestadas",
    "Llamadas_Abandonadas",
    "Diferencia_Llamadas",
]

if (df["Llamadas_Ofrecidas"] <= 0).any() or (df[columnas[1:3]] < 0).any().any():
    raise ValueError("Revisa los conteos de llamadas.")

if (df["AHT_Segundos"] < 0).any() or not df["NDS_Decimal"].between(0, 1).all():
    raise ValueError("Revisa el tiempo de gestión y el nivel de servicio.")

# Comprobar la diferencia entre llamadas ofrecidas y clasificadas
diferencia = (
    df["Llamadas_Ofrecidas"]
    - df["Llamadas_Contestadas"]
    - df["Llamadas_Abandonadas"]
)

if (diferencia != df["Diferencia_Llamadas"]).any():
    raise ValueError("La columna Diferencia_Llamadas no coincide con los conteos.")

print(f"Validación correcta: {len(df)} registros, 12 meses y 6 servicios.")
print(f"Registros con diferencias: {diferencia.ne(0).sum()}")


# Calcular las tasas a partir de los totales de cada grupo
def calcular_tasas(totales):
    ofrecidas = totales["Llamadas_Ofrecidas"]

    return totales.assign(
        Atencion_pct=100 * totales["Llamadas_Contestadas"] / ofrecidas,
        Abandono_pct=100 * totales["Llamadas_Abandonadas"] / ofrecidas,
        Diferencia_pct=100 * totales["Diferencia_Llamadas"] / ofrecidas,
    )


anual = df[columnas].sum().to_frame().T
por_mes = df.groupby("Fecha")[columnas].sum()
por_servicio = df.groupby("Service Name")[columnas].sum()

for titulo, totales in [
    ("TOTAL 2019", anual),
    ("POR MES", por_mes),
    ("POR SERVICIO", por_servicio),
]:
    print(f"\n{titulo}")
    print(calcular_tasas(totales).round(2).to_string())