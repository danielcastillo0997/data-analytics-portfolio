# 📊 Call Center Performance Dashboard

Análisis del desempeño de dos centros de contacto de Latinoamérica con Python, SQL y Power BI.

| Caso de estudio | Periodo analizado | Informe interactivo |
| --- | --- | --- |
| 🇨🇴 Línea 195 de Bogotá, Colombia | Enero a septiembre de 2026 | [Descargar dashboard de Bogotá](colombia-linea-195/dashboard/linea_195_2026.pbix) |
| 🇵🇦 Caja del Seguro Social de Panamá | Enero a diciembre de 2019 | [Descargar dashboard de Panamá](panama-css/dashboard/call_center_panama_2019.pbix) |

Para explorar los informes, descarga los archivos `.pbix` y ábrelos en Power BI Desktop. Cada caso se analiza por separado porque las fuentes cubren distintos periodos, canales y métodos de medición.

## 👨‍💻 Perfil profesional

| Información | Detalle |
| :--- | :--- |
| 👤 Nombre | Juan Daniel Castillo Muñoz |
| 🎓 Profesión | Economista |
| 🏛️ Universidad | Universidad de La Salle |
| 📜 Matrícula profesional | N.º 67425 |
| 📊 Enfoque profesional | Análisis de datos e inteligencia de negocios |
| ⚙️ Áreas de interés | Automatización de procesos y análisis económico |
| 🌎 Ubicación | Bogotá, Colombia |
| 💻 GitHub | [danielcastillo0997](https://github.com/danielcastillo0997) |

## 🛠️ Tecnologías del proyecto

![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power_Query-107C41?style=for-the-badge)
![DAX](https://img.shields.io/badge/DAX-F2C811?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=black)

## 🎯 Objetivos

- Analizar el volumen de llamadas por periodo y servicio.
- Evaluar las tasas de atención y abandono según la cobertura de cada fuente.
- Identificar tendencias operativas y diferencias entre canales.
- Analizar los tiempos de gestión y la participación del asistente virtual.
- Automatizar la extracción, transformación y validación de datos.
- Construir dashboards interactivos y formular recomendaciones basadas en los resultados.

## 🇨🇴 Colombia · Línea 195 de Bogotá

Analicé el tráfico mensual de la Línea 195 y la evolución de las llamadas gestionadas por el asistente virtual Alex. Para evaluar el abandono, extraje los registros de Bogotá Te Escucha, C2C y Anticorrupción.

**Fuentes**

- [Informe de septiembre de 2026 · Colombia Compra Eficiente](https://operaciones.colombiacompra.gov.co/sites/cce_public/files/files_2020/cce_tienda_virtual/pago_septiembre_documentacion_soporte.pdf). La página 27 contiene el tráfico mensual y las páginas 30, 33 y 34 contienen los datos de los tres canales.
- [Informe de abril de 2026 · Colombia Compra Eficiente](https://operaciones.colombiacompra.gov.co/sites/cce_public/files/documentos_adicionales_oc/8.1_pago_abril_2026_documentacion_tecnica.pdf). Lo utilicé para contrastar las cifras de abril.

**Datos procesados**

- [Tráfico de la Línea 195](colombia-linea-195/data/processed/linea_195_trafico_2026.csv) · 9 registros, uno por mes.
- [Llamadas por canal](colombia-linea-195/data/processed/linea_195_enero_septiembre_2026.csv) · 27 registros, uno por mes y canal.

### Resultados de enero a septiembre de 2026

| Indicador | Resultado | Cobertura |
| --- | ---: | --- |
| Llamadas totales | 194.747 | Línea 195 |
| Llamadas que llegaron a agentes humanos | 153.097 | Línea 195 |
| Llamadas gestionadas por Alex | 41.650 | Línea 195 |
| Participación de Alex | 21,39 % | Línea 195 |
| Llamadas ofrecidas | 20.218 | Tres canales analizados |
| Llamadas contestadas | 19.505 | Tres canales analizados |
| Llamadas abandonadas | 712 | Tres canales analizados |
| Tasa de abandono | 3,52 % | Tres canales analizados |

El tráfico general ya incluye parte de las llamadas del detalle por canal. Por eso, las dos tablas se consultan por separado y sus volúmenes no se suman.

### Abandono por canal

| Canal | Ofrecidas | Contestadas | Abandonadas | Tasa de abandono |
| --- | ---: | ---: | ---: | ---: |
| Anticorrupción | 3.416 | 3.208 | 207 | 6,06 % |
| C2C | 4.647 | 4.373 | 274 | 5,90 % |
| Bogotá Te Escucha | 12.155 | 11.924 | 231 | 1,90 % |
| **Total** | **20.218** | **19.505** | **712** | **3,52 %** |

### Hallazgos y recomendaciones

- **Participación de Alex.** Alcanzó su máximo en junio, con el 32,64 % del tráfico. El mayor volumen de llamadas gestionadas por Alex se registró en agosto, con 6.659.
- **Abandono.** Anticorrupción tuvo la tasa más alta, mientras que C2C registró el mayor número de abandonos. C2C concentró el 38,48 % de los abandonos de los tres canales.
- **Seguimiento.** Priorizar la revisión de C2C por volumen y de Anticorrupción por tasa. Para investigar las causas, conviene contrastar los resultados con los tiempos de espera y la disponibilidad de agentes por franja horaria.

### Calidad de los datos

En los nueve meses, la suma de las llamadas que llegaron a agentes humanos y las gestionadas por Alex coincide con el tráfico total de la línea.

En mayo, Anticorrupción registró 368 llamadas ofrecidas, 353 contestadas y 14 abandonadas. La diferencia de una llamada se conserva en la columna `Diferencia` para mantener los conteos originales.

### Cómo explorar el dashboard de Bogotá

El filtro **Mes** actualiza las tarjetas, la tabla y las barras por canal. El gráfico de participación de Alex conserva los nueve meses para facilitar la comparación.

Al seleccionar una barra, la tasa de abandono se recalcula para ese canal. El volumen de la línea y la participación de Alex mantienen su cobertura general.

## 🇵🇦 Panamá · Caja del Seguro Social

Analicé 72 registros mensuales de seis servicios del centro de contactos de la CSS, entre enero y diciembre de 2019. Cada registro representa un servicio en un mes.

**Fuente** · [Portal de Datos Abiertos de Panamá](https://www.datosabiertos.gob.pa/dataset/css-estadisticas-de-centro-de-contactos-2019) · [Documentación de los datos originales](panama-css/data/raw/README.md)

[Consultar los datos procesados](panama-css/data/processed/call_center_panama_2019.csv)

El filtro **Servicio** actualiza las cuatro tarjetas, el gráfico de abandono mensual y la tabla de resultados. Selecciona **Todas** para consultar el total del centro de contactos.

### Resultados de 2019

| Indicador anual | Resultado |
| --- | ---: |
| Llamadas ofrecidas | 4.998.425 |
| Llamadas contestadas | 4.576.862 |
| Llamadas abandonadas | 409.117 |
| Tasa de atención | 91,57 % |
| Tasa de abandono | 8,18 % |
| Tiempo medio de gestión ponderado por llamadas contestadas (AHT) | 164,02 segundos |
| Llamadas sin conciliar | 12.446 (0,25 % de las ofrecidas) |

### Hallazgos y recomendaciones

- **Evolución mensual.** La tasa de abandono alcanzó su mínimo en junio (3,68 %) y su máximo en septiembre (12,01 %). Entre ambos meses aumentó 8,33 puntos porcentuales.
- **Concentración de los abandonos.** `CITAS_MEDICAS_CORE` recibió el 79,65 % de las llamadas ofrecidas y concentró el 94,28 % de los abandonos. Su tasa de abandono fue del 9,69 %, frente al 8,18 % del centro en general.
- **Tiempo medio de gestión.** El AHT ponderado fue de 164,02 segundos por llamada contestada, aproximadamente 2 minutos y 44 segundos.
- **Seguimiento.** Priorizar la revisión de `CITAS_MEDICAS_CORE` entre julio y septiembre. En septiembre, este servicio registró 54.159 de los 56.326 abandonos del centro. Para identificar las causas del aumento, conviene contrastar el volumen de llamadas con los tiempos de espera y la disponibilidad de agentes.

### Calidad de los datos

Los 72 registros cubren los 12 meses y los seis servicios. No se encontraron campos vacíos ni registros duplicados por año, mes y servicio.

En 35 registros, las llamadas contestadas y abandonadas sumaron menos que las ofrecidas. La diferencia acumulada fue de 12.446 llamadas. Conservé los conteos originales y mostré la diferencia por separado en el dashboard.

Esta diferencia explica por qué las tasas de atención y abandono suman el 99,75 % de las llamadas ofrecidas.

## 📈 Indicadores de desempeño (KPIs)

| Indicador | Cálculo |
| --- | --- |
| Llamadas ofrecidas, contestadas y abandonadas | Suma de los conteos de cada tipo |
| Tasa de atención | Llamadas contestadas ÷ llamadas ofrecidas × 100 |
| Tasa de abandono | Llamadas abandonadas ÷ llamadas ofrecidas × 100 |
| Llamadas sin conciliar | Llamadas ofrecidas − contestadas − abandonadas |
| Participación de Alex | Llamadas gestionadas por Alex ÷ tráfico total de la Línea 195 × 100 |
| Tiempo medio de gestión (AHT) | Suma de los segundos de gestión de cada registro multiplicados por sus llamadas contestadas ÷ total de llamadas contestadas |

Las tasas se calculan después de sumar las llamadas del periodo o canal seleccionado. Así, los meses con mayor volumen tienen el peso correspondiente en el resultado acumulado.

El CSV de Panamá también incluye el nivel de servicio (NDS) de cada registro en formato decimal.

## 🔄 Metodología

1. **Extracción.** Utilicé el CSV original de Panamá y extraje las tablas de Bogotá desde el PDF con `pypdf`.
2. **Transformación.** Estandaricé las fechas y los conteos con Python y pandas. En Panamá convertí el AHT a segundos y el NDS a valores decimales.
3. **Validación.** Revisé la cobertura mensual, los duplicados y las diferencias de conciliación.
4. **Análisis SQL.** Calculé los indicadores con SQLite y contrasté los resultados con Python.
5. **Modelado.** Definí los tipos de datos en Power Query. En Bogotá relacioné el tráfico mensual con el detalle por canal mediante la fecha, con una relación de uno a varios y filtro en una sola dirección.
6. **Visualización.** Construí las medidas DAX y comprobé los resultados de los dashboards frente a los cálculos de Python y SQL.

## 🐍 Scripts de análisis

| Caso | Script | Función |
| --- | --- | --- |
| Bogotá | [01_extract_calls.py](colombia-linea-195/scripts/01_extract_calls.py) | Extrae los conteos de los tres canales y revisa la conciliación. |
| Bogotá | [02_extract_traffic.py](colombia-linea-195/scripts/02_extract_traffic.py) | Extrae el tráfico mensual y calcula la participación de Alex. |
| Bogotá | [03_kpis_sql.py](colombia-linea-195/scripts/03_kpis_sql.py) | Calcula el abandono por canal y la participación de Alex con SQLite. |
| Panamá | [01_explore_data.py](panama-css/scripts/01_explore_data.py) | Explora la fuente original y revisa la calidad de los datos. |
| Panamá | [02_transform_data.py](panama-css/scripts/02_transform_data.py) | Genera el CSV procesado para el análisis y Power BI. |
| Panamá | [03_validate_kpis.py](panama-css/scripts/03_validate_kpis.py) | Valida el CSV y calcula los indicadores con pandas. |
| Panamá | [04_kpis_sql.py](panama-css/scripts/04_kpis_sql.py) | Reproduce los indicadores de volumen y las tasas con SQLite. |

## ▶️ Cómo reproducir el análisis

Desde la raíz de `data-analytics-portfolio`, crea un entorno virtual con Python 3.13 e instala las dependencias en PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\01-call-center-performance-dashboard\requirements.txt
```

### Consultar los indicadores con los CSV publicados

```powershell
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\colombia-linea-195\scripts\03_kpis_sql.py
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\03_validate_kpis.py
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\04_kpis_sql.py
```

### Regenerar los CSV desde las fuentes originales

Descarga los archivos originales y conserva sus nombres dentro de las carpetas indicadas.

| Archivo | Carpeta de destino |
| --- | --- |
| [pago_septiembre_documentacion_soporte.pdf](https://operaciones.colombiacompra.gov.co/sites/cce_public/files/files_2020/cce_tienda_virtual/pago_septiembre_documentacion_soporte.pdf) | `01-call-center-performance-dashboard/colombia-linea-195/data/raw/` |
| `dnasa_2019.csv` del [Portal de Datos Abiertos de Panamá](https://www.datosabiertos.gob.pa/dataset/css-estadisticas-de-centro-de-contactos-2019) | `01-call-center-performance-dashboard/panama-css/data/raw/` |

Crea las carpetas `raw` si hace falta. Ejecuta los siguientes comandos desde la raíz del repositorio.

```powershell
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\colombia-linea-195\scripts\01_extract_calls.py
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\colombia-linea-195\scripts\02_extract_traffic.py
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\01_explore_data.py
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\02_transform_data.py
```

Los scripts regeneran los CSV en `data/processed/`. Para verificar los indicadores, vuelve a ejecutar los comandos del apartado anterior.

## 📂 Estructura del proyecto

    01-call-center-performance-dashboard/
    ├── README.md
    ├── requirements.txt
    ├── colombia-linea-195/
    │   ├── dashboard/
    │   │   └── linea_195_2026.pbix
    │   ├── data/
    │   │   └── processed/
    │   │       ├── linea_195_enero_septiembre_2026.csv
    │   │       └── linea_195_trafico_2026.csv
    │   └── scripts/
    │       ├── 01_extract_calls.py
    │       ├── 02_extract_traffic.py
    │       └── 03_kpis_sql.py
    └── panama-css/
        ├── dashboard/
        │   └── call_center_panama_2019.pbix
        ├── data/
        │   ├── raw/
        │   │   └── README.md
        │   └── processed/
        │       └── call_center_panama_2019.csv
        └── scripts/
            ├── 01_explore_data.py
            ├── 02_transform_data.py
            ├── 03_validate_kpis.py
            └── 04_kpis_sql.py

Los archivos originales se conservan localmente. El repositorio incluye los datos procesados, los scripts y los informes de Power BI.

## 🚀 Estado del proyecto

| Fase | Panamá · CSS | Colombia · Línea 195 |
| --- | --- | --- |
| Recolección y transformación | Completada | Completada |
| Validación con Python y análisis SQL | Completada | Completada |
| Modelado y medidas DAX | Completada | Completada |
| Dashboard en Power BI | Publicado | Publicado |
| Resultados y recomendaciones | Documentados | Documentados |

Ambos casos están disponibles para consulta en los periodos indicados.

## 📄 Licencia

El código original del proyecto se distribuye bajo la [licencia MIT](../LICENSE). Los datos de terceros conservan las condiciones de uso establecidas por sus respectivas fuentes.

Los datos procesados de Panamá proceden del conjunto [CSS - Estadísticas de Centro de Contactos 2019](https://www.datosabiertos.gob.pa/dataset/css-estadisticas-de-centro-de-contactos-2019), publicado bajo licencia Creative Commons Attribution (CC BY).

Los datos de Bogotá proceden de los informes de supervisión de la Línea 195 publicados por Colombia Compra Eficiente. Las fuentes y las transformaciones se describen en la sección de Colombia y en la metodología.

---

## 👨‍💻 Autor

**Juan Daniel Castillo Muñoz**

Economista | Universidad de La Salle

Matrícula profesional N.º 67425

**Data Analytics | Business Intelligence | Automation**

Bogotá, Colombia 🇨🇴

[GitHub](https://github.com/danielcastillo0997)