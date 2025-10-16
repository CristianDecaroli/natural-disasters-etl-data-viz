import pandas as pd

def extract_data(path):
    '''Cargar el dataset desde un archivo CSV'''
    df = pd.read_csv(path)  # Lee el CSV y lo guarda en un DataFrame
    return df  # Devuelve el DataFrame cargado
