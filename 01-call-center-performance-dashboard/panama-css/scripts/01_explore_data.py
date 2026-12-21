# Proyecto: Call Center Performance Dashboard
# Caso de estudio: Panamá - CSS 2019
# Autor: Juan Daniel Castillo Muñoz

from pathlib import Path
import pandas as pd

# Ubicación del archivo original
base_dir = Path(__file__).resolve().parents[1]
file_path = base_dir / "data" / "raw" / "dnasa_2019.csv"

# Importar los datos
df = pd.read_csv(file_path, sep=";", encoding="latin-1")

# Eliminar espacios de los encabezados
df.columns = df.columns.str.strip()

# Exploración inicial
print("\nPRIMEROS REGISTROS")
print(df.head())

print("\nDIMENSIONES")
print(df.shape)

print("\nTIPOS DE DATOS")
print(df.dtypes)

print("\nVALORES NULOS")
print(df.isnull().sum())

print("\nREGISTROS DUPLICADOS")
print(df.duplicated(subset=["Año", "Mes", "Service Name"]).sum())
# Validar la cobertura de la información
print("\nCOBERTURA DE LOS DATOS")

print("Meses:", df["Mes"].nunique())
print("Servicios:", df["Service Name"].nunique())

# Conciliar las cantidades de llamadas
df["Diferencia_Llamadas"] = (
    df["Llamadas_Ofrecidas"]
    - df["Llamadas_Contestadas"]
    - df["Llamadas_Abandonadas"]
)

# Filtrar registros que presentan diferencias
inconsistencias = df[df["Diferencia_Llamadas"] != 0]

print("\nVALIDACIÓN DE CONSISTENCIA")
print("Registros con diferencias:", len(inconsistencias))
print("Total diferencias:", df["Diferencia_Llamadas"].sum())

# Mostrar las primeras cinco diferencias
print("\nDETALLE DE DIFERENCIAS")
print(inconsistencias[
    ["Mes", "Service Name", "Diferencia_Llamadas"]
].head())