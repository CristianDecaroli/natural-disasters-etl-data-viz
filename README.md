## Descripción del Proyecto
Este proyecto implementa un pipeline ETL modular para datos de desastres (1970-2021), utilizando Python y pandas.  
El flujo de trabajo extrae datos crudos en CSV, los transforma para análisis y los carga como archivo Parquet para mantener el tipo de datos tras su transformación.  
La base de código está organizada para claridad y mantenibilidad, con cada etapa del ETL en su propio directorio.

## Flujo de Ejecución
- 1. **Ejecutar ETL completo**: Ejecutar `main.py` directamente (ej. `python main.py`).
- 2. **Dependencias**: Instalar desde `requirements.txt` (`pandas`, `matplotlib`, `seaborn`, `jupyter`).
- 3. **Notebook Jupyter** (`EDA.ipynb`) se utilizó para el EDA y visualizaciones.

## Estructura del Proyecto
```plain
etl/
├── data/
│   ├── raw_data-1970-2021_DISASTERS.csv --> Datos crudos (original)
│   └── processed_data-1970-2021_DISASTERS.parquet --> Datos procesados (resultado).
├── extract/
│   └── extract.py
├── transform/
│   └── transform.py
├── load/
│   └── load.py
├── main.py
├── EDA.ipynb --> Toma los datos procesados y realiza análisis exploratorio y visualizaciones.
├── requirements.txt
└── README.md
```

## Arquitectura y Flujo de Datos
- **main.py** orquesta el proceso ETL:
  1. **Extracción**: Carga datos crudos desde CSV mediante `extract/extract.py` (`extract_data`).
  2. **Transformación**: Aplica transformaciones desde `transform/transform.py`:
     - `filter_columns`: Selecciona columnas relevantes.
     - `transform_date`: Combina año/mes en una columna datetime.
     - `parse_and_depurate`: Limpia y optimiza columnas categóricas.
  3. **Carga**: Guarda los datos procesados en formato Parquet mediante `load/load.py` (`load_data`).

- Los archivos de datos se almacenan en `data/`:
  - `raw_data-1970-2021_DISASTERS.csv` → datos crudos
  - `processed_data-1970-2021_DISASTERS.parquet` → datos procesados que se generarán tras ejecutar main.py. Habrá un .parquet cargado en el repositorio para facilitar el EDA, si se desea ejecutar el main.py nuevamente, se sobreescribirá este archivo.

## Patrones y Convenciones Clave
- **Firmas de funciones** simples, usando pandas DataFrames como entrada y salida.
- **Transformaciones** encadenadas con `.pipe()` de pandas para mayor legibilidad y composición.
- **Columnas categóricas** limpias eliminando espacios y reemplazando valores nulos por `'unknown'`.
- **Conversiones de tipo** usando tipos "nullable" de pandas (`Int32`, `Int64`) para manejar valores faltantes.
- **Sin estado global**: Todos los datos fluyen a través de argumentos y retornos de funciones.

## Referencias
- Orquestación ETL: `main.py`
- Lógica de extracción: `extract/extract.py`
- Lógica de transformación: `transform/transform.py`
- Lógica de carga: `load/load.py`
- Archivos de datos: `data/`
- EDA: `EDA.ipynb`
- Requisitos: `requirements.txt`
