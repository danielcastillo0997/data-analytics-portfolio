from pathlib import Path
import re

import pandas as pd
from pypdf import PdfReader


base = Path(__file__).resolve().parents[1]
archivo = base / "data" / "raw" / "pago_septiembre_documentacion_soporte.pdf"
pdf = PdfReader(archivo)

# Páginas del PDF con las tablas mensuales de enero a septiembre.
paginas = {
    "Bogotá Te Escucha": 30,
    "C2C": 33,
    "Anticorrupción": 34,
}

meses = pd.date_range("2026-01-01", periods=9, freq="MS")
tablas = []

for canal, pagina in paginas.items():
    texto = pdf.pages[pagina - 1].extract_text(extraction_mode="layout")
    datos = {"Fecha": meses, "Canal": canal, "Pagina_PDF": pagina}

    for indicador in ("Ofrecidas", "Contestadas", "Abandonadas"):
        fila = next(
            linea for linea in texto.splitlines()
            if f"Llamadas {indicador}" in linea
        )

        valores = re.findall(r"[0-9.]+", fila.split(indicador)[-1])
        if len(valores) != len(meses):
            raise ValueError(f"Revisa {canal}, página {pagina}, {indicador}")

        datos[f"Llamadas_{indicador}"] = [
            int(valor.replace(".", "")) for valor in valores
        ]

    tablas.append(pd.DataFrame(datos))

df = pd.concat(tablas, ignore_index=True)

df["Diferencia"] = (
    df["Llamadas_Ofrecidas"]
    - df["Llamadas_Contestadas"]
    - df["Llamadas_Abandonadas"]
)

if df.duplicated(["Fecha", "Canal"]).any():
    raise ValueError("Hay registros duplicados por mes y canal.")

print("Registros extraídos:", len(df))
print("Filas con diferencias:", df["Diferencia"].ne(0).sum())
print(df.loc[df["Diferencia"].ne(0)].to_string(index=False))

columnas = [
    "Llamadas_Ofrecidas",
    "Llamadas_Contestadas",
    "Llamadas_Abandonadas",
    "Diferencia",
]
print(df.groupby("Canal")[columnas].sum().to_string())

salida = base / "data" / "processed" / "linea_195_enero_septiembre_2026.csv"
salida.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(salida, index=False, encoding="utf-8-sig")
print("Archivo generado:", salida)