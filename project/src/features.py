import pandas as pd
import numpy as np

def generate_features(df):
    """
    Versión blindada para evitar 'nans' en las décadas.
    """
    # Análisis Temporal (Manejando NaT)
    df['year'] = df['Release Date'].dt.year
    df['month'] = df['Release Date'].dt.month
    
    # Creamos la década solo para los que tienen año, el resto 'Unknown'
    def get_decade(year):
        if pd.isna(year):
            return "Unknown"
        return str(int((year // 10) * 10)) + "s"
    
    df['decade'] = df['year'].apply(get_decade)
    
    # Tamaño del Equipo
    # Aseguramos que Team sea lista (por si acaso hay algún nulo residual)
    df['team_count'] = df['Team'].apply(lambda x: len(x) if isinstance(x, list) else 0)
    
    df['team_size_type'] = df['team_count'].apply(
        lambda x: 'Solo/Indie' if x == 1 else ('Medium' if x == 2 else 'Large/AAA')
    )
    
    # Complejidad de Género
    df['genre_count'] = df['Genres'].apply(lambda x: len(x) if isinstance(x, list) else 0)
    df['is_multi_genre'] = df['genre_count'] > 1
    
    return df