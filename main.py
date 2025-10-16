import os
from extract.extract import extract_data
from transform.transform import filter_columns, transform_date, parse_and_depurate
from load.load import load_data

def main():
    '''Función principal que orquesta el flujo ETL completo'''

    # 1) Extract: leer los datos crudos desde CSV
    raw_data = extract_data('data/raw_data-1970-2021_DISASTERS.csv')

    # 2) Transform (encadenando pasos con pipe)
    processed_data = (
        raw_data
        .pipe(filter_columns)       # Filtrar solo las columnas útiles
        .pipe(transform_date)       # Unificar año y mes en columna Date tipo datetime
        .pipe(parse_and_depurate)   # Convertir tipos y depurar columnas categóricas
    )

    # 3) Load: guardar el DataFrame procesado en formato Parquet
    os.makedirs('data', exist_ok=True)  # Crea la carpeta 'data' si no existe
    load_data(processed_data, 'data/processed_data-1970-2021_DISASTERS.parquet')  # Guardar archivo

    print("ETL completado.")  # Mensaje de confirmación de ejecución

if __name__ == '__main__':
    main()  # Ejecuta el ETL cuando se corre el script directamente