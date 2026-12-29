from pathlib import Path

import pandas as pd
from pypdf import PdfReader


base = Path(__file__).resolve().parents[1]
archivo = base / "data" / "raw" / "pago_septiembre_documentacion_soporte.pdf"
pdf = PdfReader(archivo)

# La página 27 resume el tráfico de enero a septiembre.
texto = pdf.pages[26].extract_text(extraction_mode="layout")
meses = pd.date_range("2026-01-01", periods=9, freq="MS")


def leer_fila(etiqueta):
    for linea in texto.splitlines():
        linea = linea.strip()
        if linea.startswith(etiqueta):
            valores = linea[len(etiqueta):].split()
            if len(valores) == len(meses):
                return [int(valor.replace(".", "")) for valor in valores]
    raise ValueError(f"No se encontraron los nueve meses de {etiqueta}")


df = pd.DataFrame({
    "Fecha": meses,
    "Llamadas_Total": leer_fila("Llamadas Total SGAM Línea 195"),
    "Entrantes_Humanos": leer_fila("Total Entrantes Agente Humano"),
    "Gestionadas_Alex": leer_fila("Gestionadas AI Agent"),
    "Pagina_PDF": 27,
})

# Comprobar que ambas partes sumen el total de cada mes.
suma = df["Entrantes_Humanos"] + df["Gestionadas_Alex"]
if (suma != df["Llamadas_Total"]).any():
    raise ValueError("Hay diferencias entre el total y sus componentes.")

df["Participacion_Alex"] = df["Gestionadas_Alex"] / df["Llamadas_Total"]
df["Participacion_Humanos"] = df["Entrantes_Humanos"] / df["Llamadas_Total"]

print(df.to_string(index=False, formatters={
    "Participacion_Alex": "{:.2%}".format,
    "Participacion_Humanos": "{:.2%}".format,
}))

total = df["Llamadas_Total"].sum()
alex = df["Gestionadas_Alex"].sum()
print(f"Total del periodo: {total}")
print(f"Participación de Alex: {alex / total:.2%}")

salida = base / "data" / "processed" / "linea_195_trafico_2026.csv"
df.to_csv(salida, index=False, encoding="utf-8-sig")
print("Archivo generado:", salida)