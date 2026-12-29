# 📊 Call Center Performance Dashboard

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
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

## 📌 Descripción del proyecto

Este proyecto analiza el desempeño operativo de centros de contacto en Latinoamérica a partir de fuentes públicas. El objetivo es identificar tendencias en el volumen de llamadas, la atención, el abandono y los tiempos de gestión para apoyar la toma de decisiones.

El primer caso desarrollado corresponde a la Caja del Seguro Social de Panamá. El siguiente caso será la Línea 195 de Bogotá.

## 🎯 Objetivos

- Analizar el volumen de llamadas por periodo y servicio.
- Evaluar las tasas de atención y abandono.
- Identificar tendencias operativas y diferencias entre servicios.
- Analizar los tiempos de gestión.
- Aplicar técnicas de limpieza, transformación y validación de datos.
- Construir indicadores de desempeño y dashboards interactivos en Power BI.
- Formular conclusiones y recomendaciones basadas en los datos.

## 🌎 Casos de estudio

| País | Entidad | Periodo inicial | Estado |
| --- | --- | --- | --- |
| 🇨🇴 Colombia | Línea 195 de Bogotá | 2026 | Fuentes identificadas, análisis pendiente |
| 🇵🇦 Panamá | Caja del Seguro Social (CSS) | 2019 | Análisis y dashboard disponibles |

Cada caso se analiza por separado debido a las diferencias entre los periodos, los canales de atención y las metodologías de las fuentes.

### 🇨🇴 Colombia - Línea 195 de Bogotá

El análisis se centrará en el desempeño del centro de atención ciudadana de Bogotá, sus canales de atención y el cumplimiento de los niveles de servicio.

**Fuente:** Colombia Compra Eficiente.

[Consultar el informe de operación de abril de 2026](https://operaciones.colombiacompra.gov.co/sites/cce_public/files/documentos_adicionales_oc/8.1_pago_abril_2026_documentacion_tecnica.pdf)

### 🇵🇦 Panamá - Caja del Seguro Social

Analicé 72 registros mensuales de seis servicios del centro de contactos de la CSS, correspondientes a enero-diciembre de 2019. Cada registro representa un servicio en un mes.

**Fuente:** Portal de Datos Abiertos de Panamá. El conjunto de datos fue publicado por la Dirección Nacional de Asistencia de los Servicios al Asegurado de la CSS bajo licencia Creative Commons Attribution (CC BY).

[Consultar la fuente oficial](https://www.datosabiertos.gob.pa/dataset/css-estadisticas-de-centro-de-contactos-2019) · [Ver la documentación de los datos originales](panama-css/data/raw/README.md)

#### Dashboard de Power BI

[Descargar el dashboard de Power BI](panama-css/dashboard/call_center_panama_2019.pbix) · [Consultar los datos procesados](panama-css/data/processed/call_center_panama_2019.csv)

Para explorar el informe, descarga el archivo `.pbix` y ábrelo en Power BI Desktop. El filtro **Servicio** actualiza las cuatro tarjetas, el gráfico de abandono mensual y la tabla de resultados. Selecciona **Todas** para consultar el total del centro de contactos.

#### Resultados de Panamá · 2019

| Indicador anual | Resultado |
| --- | ---: |
| Llamadas ofrecidas | 4.998.425 |
| Llamadas contestadas | 4.576.862 |
| Llamadas abandonadas | 409.117 |
| Tasa de atención | 91,57 % |
| Tasa de abandono | 8,18 % |
| Tiempo medio de gestión ponderado por llamadas contestadas (AHT) | 164,02 segundos |
| Llamadas sin conciliar | 12.446 (0,25 % de las ofrecidas) |

#### Hallazgos

- **Evolución mensual.** La tasa de abandono alcanzó su mínimo en junio (3,68 %) y su máximo en septiembre (12,01 %). Entre ambos meses aumentó 8,33 puntos porcentuales.
- **Concentración de los abandonos.** `CITAS_MEDICAS_CORE` recibió el 79,65 % de las llamadas ofrecidas y concentró el 94,28 % de los abandonos. Su tasa de abandono fue del 9,69 %, frente al 8,18 % del centro en general.
- **Tiempo medio de gestión.** El AHT ponderado fue de 164,02 segundos por llamada contestada, aproximadamente 2 minutos y 44 segundos.

#### Calidad de los datos

Los 72 registros cubren los 12 meses y los seis servicios. No se encontraron campos vacíos ni registros duplicados por año, mes y servicio.

En 35 registros, las llamadas contestadas y abandonadas sumaron menos que las ofrecidas. La diferencia acumulada fue de 12.446 llamadas. Conservé los conteos originales y mostré la diferencia por separado en el dashboard.

Esta diferencia explica por qué las tasas de atención y abandono suman el 99,75 % de las llamadas ofrecidas.

#### Recomendación de análisis

Priorizar la revisión de `CITAS_MEDICAS_CORE` entre julio y septiembre. En septiembre, este servicio registró 54.159 de los 56.326 abandonos del centro. Para identificar las causas del aumento, sería necesario contrastar el volumen de llamadas con los tiempos de espera y la disponibilidad de agentes.

## 📈 Indicadores de desempeño (KPIs)

| Indicador | Cálculo o descripción |
| --- | --- |
| Llamadas ofrecidas (Offered Calls) | Suma de las llamadas ofrecidas |
| Llamadas contestadas (Answered Calls) | Suma de las llamadas contestadas |
| Llamadas abandonadas (Abandoned Calls) | Suma de las llamadas abandonadas |
| Tasa de atención (Answer Rate) | Llamadas contestadas ÷ llamadas ofrecidas × 100 |
| Tasa de abandono (Abandonment Rate) | Llamadas abandonadas ÷ llamadas ofrecidas × 100 |
| Tiempo medio de gestión (AHT) | Promedio de los tiempos de gestión ponderado por las llamadas contestadas |
| Llamadas sin conciliar | Llamadas ofrecidas − contestadas − abandonadas |

Las tasas se calculan después de sumar las llamadas del periodo o servicio seleccionado. El AHT se calcula multiplicando los segundos de gestión de cada registro por sus llamadas contestadas, sumando esos productos y dividiendo el resultado entre el total de llamadas contestadas.

El CSV procesado también incluye el nivel de servicio (NDS) de cada registro en formato decimal. El tiempo medio de respuesta (ASA) y la tasa de ocupación quedan previstos para los casos en que la fuente permita calcularlos.

## 🔄 Metodología

1. **Extracción.** Descargué los archivos originales del Portal de Datos Abiertos de Panamá.
2. **Exploración.** Revisé la estructura, los tipos de datos, la cobertura mensual, los duplicados y los valores vacíos con Python y pandas.
3. **Transformación.** Convertí los meses en fechas, el AHT en segundos y el NDS en valores decimales. También calculé la diferencia entre las llamadas ofrecidas, contestadas y abandonadas.
4. **Validación.** Comprobé los conteos y calculé las tasas por año, mes y servicio.
5. **Análisis SQL.** Reproduje los cálculos con SQLite y contrasté los resultados con Python.
6. **Modelado y visualización.** Importé el CSV procesado en Power BI, definí los tipos de datos en Power Query y construí las medidas DAX.
7. **Interpretación.** Identifiqué los meses y servicios con mayor abandono y documenté las diferencias de conciliación.

## 🐍 Scripts de análisis de Panamá

| Script | Función |
| --- | --- |
| [01_explore_data.py](panama-css/scripts/01_explore_data.py) | Explora la fuente original y revisa la calidad de los datos. |
| [02_transform_data.py](panama-css/scripts/02_transform_data.py) | Genera el CSV procesado para el análisis y Power BI. |
| [03_validate_kpis.py](panama-css/scripts/03_validate_kpis.py) | Valida el CSV y calcula los indicadores anuales, mensuales y por servicio con pandas. |
| [04_kpis_sql.py](panama-css/scripts/04_kpis_sql.py) | Reproduce los indicadores de volumen y las tasas con SQLite en memoria. |

## ▶️ Cómo reproducir el análisis

Para consultar los indicadores con Python y SQL, puedes utilizar directamente el [CSV procesado](panama-css/data/processed/call_center_panama_2019.csv).

Desde la raíz del repositorio, ejecuta estos comandos en PowerShell con Python 3.13 instalado:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\01-call-center-performance-dashboard\requirements.txt
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\03_validate_kpis.py
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\04_kpis_sql.py
```

Para reproducir la exploración y la transformación desde la fuente original, descarga `dnasa_2019.csv` del [Portal de Datos Abiertos de Panamá](https://www.datosabiertos.gob.pa/dataset/css-estadisticas-de-centro-de-contactos-2019) y guárdalo en `01-call-center-performance-dashboard/panama-css/data/raw/`.

Desde la raíz del repositorio, ejecuta:

```powershell
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\01_explore_data.py
.\.venv\Scripts\python.exe .\01-call-center-performance-dashboard\panama-css\scripts\02_transform_data.py
```

El segundo script vuelve a generar `call_center_panama_2019.csv` en `data/processed/`. Para comprobar los resultados, ejecuta nuevamente los scripts `03_validate_kpis.py` y `04_kpis_sql.py`.

## 📂 Estructura del proyecto

    01-call-center-performance-dashboard/
    ├── README.md
    ├── requirements.txt
    ├── colombia-linea-195/
    │   ├── data/
    │   ├── scripts/
    │   └── dashboard/
    └── panama-css/
        ├── data/
        │   ├── raw/
        │   │   └── README.md
        │   └── processed/
        │       └── call_center_panama_2019.csv
        ├── scripts/
        │   ├── 01_explore_data.py
        │   ├── 02_transform_data.py
        │   ├── 03_validate_kpis.py
        │   └── 04_kpis_sql.py
        └── dashboard/
            └── call_center_panama_2019.pbix

Los archivos originales se conservan localmente. El repositorio incluye la documentación de la fuente de Panamá, el CSV procesado, los scripts y el dashboard. Las carpetas de Colombia corresponden a la estructura prevista para el segundo caso.

## 🚀 Fases del proyecto

| Fase | Panamá · CSS | Colombia · Línea 195 |
| --- | --- | --- |
| Definición del caso | Completada | Completada |
| Identificación de fuentes | Completada | Completada |
| Recolección de datos | Completada | En curso |
| Limpieza y transformación | Completada | Pendiente |
| Análisis exploratorio con Python | Completada | Pendiente |
| Consultas y análisis con SQL | Completada | Pendiente |
| Modelado de datos | Completada | Pendiente |
| Construcción de medidas DAX | Completada | Pendiente |
| Dashboard en Power BI | Publicado | Pendiente |
| Conclusiones y recomendaciones | Documentadas | Pendiente |
| Documentación del caso | Disponible | Pendiente |

## 📊 Estado del proyecto

![Status](https://img.shields.io/badge/Status-En_desarrollo-orange?style=for-the-badge)

El caso de Panamá ya está disponible para consulta. El próximo paso es extraer y estructurar los indicadores de los informes de la Línea 195 de Bogotá.

## 📄 Licencia

El código original del proyecto se distribuye bajo la [licencia MIT](../LICENSE). Los datos de terceros conservan las condiciones de uso establecidas por sus respectivas fuentes.

Los datos procesados de Panamá proceden del conjunto [CSS - Estadísticas de Centro de Contactos 2019](https://www.datosabiertos.gob.pa/dataset/css-estadisticas-de-centro-de-contactos-2019), publicado bajo licencia Creative Commons Attribution (CC BY). Las transformaciones realizadas se describen en la sección de metodología.

---

## 👨‍💻 Autor

**Juan Daniel Castillo Muñoz**

Economista | Universidad de La Salle

Matrícula profesional N.º 67425

**Data Analytics | Business Intelligence | Automation**

Bogotá, Colombia 🇨🇴

[GitHub](https://github.com/danielcastillo0997)
