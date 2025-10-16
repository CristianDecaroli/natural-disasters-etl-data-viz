def load_data(df, filename):
    '''Guarda el DataFrame en formato Parquet en la ruta especificada'''
    df.to_parquet(filename, index=False)  # Exporta el DataFrame a un archivo parquet sin índice
    print(f"Archivo guardado como {filename}")  # Mensaje de confirmación