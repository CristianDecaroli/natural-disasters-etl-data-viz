import pandas as pd

def filter_columns(df):
    '''Selecciona únicamente las columnas relevantes para el análisis'''
    cols_utiles = ["Start Year", "Start Month", 
                   "Disaster Group", "Disaster Subgroup", "Disaster Type", "Disaster Subtype", 
                   "Country", "Region", "Continent", 
                   "Total Deaths", "Total Affected"]
    return df[cols_utiles]  # Retorna un DataFrame con solo las columnas útiles

def transform_date(df):
    '''Unifica las columnas Start Year y Start Month en una sola columna Date de tipo datetime'''
    df["Date"] = pd.to_datetime(
        dict(year=df["Start Year"], month=df["Start Month"], day=1),
        errors="coerce"  # Convierte valores inválidos en NaT
    )
    return df.drop(columns=["Start Year", "Start Month"])  # Elimina las columnas originales de año y mes

def parse_and_depurate(df):
    '''Convierte los tipos de datos apropiados y depura las columnas categóricas'''
    
    # 1) Conversión de tipos de datos para optimizar memoria y facilitar análisis
    df = df.astype({
        "Disaster Group": "category",
        "Disaster Subgroup": "category",
        "Disaster Type": "category",
        "Disaster Subtype": "category",
        "Country": "category",
        "Region": "category",
        "Continent": "category",
        "Total Deaths": "Int32",   # Permite nulos
        "Total Affected": "Int64"  # Permite nulos
    })

    # 2) Depuración de columnas categóricas
    cat_cols = df.select_dtypes(include="category").columns
    for col in cat_cols:
        # Quita espacios, reemplaza nulos por 'unknown' y vuelve a category
        df[col] = df[col].astype(str).str.strip().replace("nan", "unknown").astype("category")

    return df  # Retorna el DataFrame con tipos convertidos y categorías depuradas







