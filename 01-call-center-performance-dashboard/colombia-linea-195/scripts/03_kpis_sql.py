from pathlib import Path
import sqlite3

import pandas as pd


carpeta = Path(__file__).resolve().parents[1] / "data" / "processed"
canales = pd.read_csv(carpeta / "linea_195_enero_septiembre_2026.csv")
trafico = pd.read_csv(carpeta / "linea_195_trafico_2026.csv")

sql_canales = """
    SELECT Canal,
           SUM(Llamadas_Ofrecidas) AS Ofrecidas,
           SUM(Llamadas_Contestadas) AS Contestadas,
           SUM(Llamadas_Abandonadas) AS Abandonadas,
           SUM(Diferencia) AS Sin_conciliar,
           ROUND(100.0 * SUM(Llamadas_Abandonadas)
                 / SUM(Llamadas_Ofrecidas), 2) AS Abandono_pct
    FROM canales
    GROUP BY Canal
    ORDER BY Abandono_pct DESC
"""

sql_trafico = """
    SELECT SUM(Llamadas_Total) AS Total_linea,
           SUM(Entrantes_Humanos) AS Entrantes_humanos,
           SUM(Gestionadas_Alex) AS Gestionadas_Alex,
           ROUND(100.0 * SUM(Gestionadas_Alex)
                 / SUM(Llamadas_Total), 2) AS Participacion_Alex_pct
    FROM trafico
"""

conexion = sqlite3.connect(":memory:")
try:
    canales.to_sql("canales", conexion, index=False)
    trafico.to_sql("trafico", conexion, index=False)

    print("ABANDONO POR CANAL")
    print(pd.read_sql_query(sql_canales, conexion).to_string(index=False))

    print("\nTRÁFICO DE LA LÍNEA 195")
    print(pd.read_sql_query(sql_trafico, conexion).to_string(index=False))
finally:
    conexion.close()