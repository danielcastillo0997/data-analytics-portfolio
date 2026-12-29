from pathlib import Path
import sqlite3

import pandas as pd


base_dir = Path(__file__).resolve().parents[1]
archivo = base_dir / "data" / "processed" / "call_center_panama_2019.csv"
df = pd.read_csv(archivo, encoding="utf-8-sig")

# Crear una base temporal con los datos del CSV
conexion = sqlite3.connect(":memory:")

try:
    df.to_sql("llamadas", conexion, index=False)

    # Calcular los indicadores para cada grupo
    consulta = """
        SELECT
            {grupo} AS Grupo,
            SUM(Llamadas_Ofrecidas) AS Llamadas_Ofrecidas,
            SUM(Llamadas_Contestadas) AS Llamadas_Contestadas,
            SUM(Llamadas_Abandonadas) AS Llamadas_Abandonadas,
            SUM(Diferencia_Llamadas) AS Diferencia_Llamadas,
            ROUND(100.0 * SUM(Llamadas_Contestadas) / SUM(Llamadas_Ofrecidas), 2) AS Atencion_pct,
            ROUND(100.0 * SUM(Llamadas_Abandonadas) / SUM(Llamadas_Ofrecidas), 2) AS Abandono_pct,
            ROUND(100.0 * SUM(Diferencia_Llamadas) / SUM(Llamadas_Ofrecidas), 2) AS Diferencia_pct
        FROM llamadas
        GROUP BY Grupo
        ORDER BY Grupo
    """

    for titulo, grupo in [
        ("TOTAL 2019", '"Año"'),
        ("POR MES", "Fecha"),
        ("POR SERVICIO", '"Service Name"'),
    ]:
        resultado = pd.read_sql_query(consulta.format(grupo=grupo), conexion)
        print(f"\n{titulo}")
        print(resultado.to_string(index=False))
finally:
    conexion.close()