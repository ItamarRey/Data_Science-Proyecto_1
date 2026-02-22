import pandas as pd
import numpy as np
import ast

def clean_k_values(value):
    # Si el valor es nulo (NaN), devolvemos 0.0
    if pd.isna(value):
        return 0.0
    
    # Convertimos a string y a mayúsculas para manejar 'k' y 'K' por igual
    val_str = str(value).upper()
    
    # Limpiamos el ruido de texto que existe como "approx" o espacios
    val_str = val_str.replace('APPROX', '').replace(' ', '').strip()
    
    # El caso de la 'K'
    if 'K' in val_str:
        try:
            # Quitamos la K, convertimos a número y multiplicamos por 1000
            number_part = val_str.replace('K', '')
            return float(number_part) * 1000
        except ValueError:
            return 0.0
            
    # Si es un número normal en formato texto (ej: "450")
    try:
        return float(val_str)
    except ValueError:
        return 0.0

def clean_list_column(value):

    if isinstance(value, (list, np.ndarray)):
        return value
    
    if pd.isna(value) or value == "":
        return []
    
    if isinstance(value, str):
        try:
            return ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return []
            
    return []

def normalize_genres(genres_list):
    """
    Toma una lista de géneros y limpia cada elemento:
    - Pasa a mayúsculas.
    - Quita puntos (R.P.G -> RPG).
    - Quita espacios extra.
    """
    if not isinstance(genres_list, list):
        return []
    
    # Limpiamos cada género de la lista
    clean_list = [str(g).upper().replace('.', '').strip() for g in genres_list]
    
    # Eliminamos duplicados por si acaso (ej: ["RPG", "rpg"])
    return list(set(clean_list))

def clean_dates(df, column_name):
    """
    Convierte la columna de fecha a datetime y gestiona errores.
    """
    df[column_name] = pd.to_datetime(df[column_name], errors='coerce')
    # Eliminamos fechas en el futuro (nuestro sabotaje de 2099)
    df.loc[df[column_name].dt.year > 2024, column_name] = pd.NaT
    return df

def smart_rating_cleaning(df):
    # Capamos Outliers
    df.loc[df['Rating'] > 5, 'Rating'] = np.nan

    # Género Principal
    df['main_genre'] = df['Genres'].apply(lambda x: x[0] if isinstance(x, list) and len(x) > 0 else "Unknown")

    # Calculamos estadísticas de referencia
    # Usamos .median() pero añadimos .fillna() por si el dataset entero estuviera roto
    global_med_rating = df['Rating'].median()
    if pd.isna(global_med_rating): global_med_rating = 3.5
    
    global_med_plays = df['Plays'].median()
    if pd.isna(global_med_plays): global_med_plays = 500

    genre_stats = df.groupby('main_genre').agg({
        'Rating': 'median',
        'Plays': 'median'
    }).rename(columns={'Rating': 'genre_med_rating', 'Plays': 'genre_med_plays'}).reset_index()

    # Merge
    df = df.merge(genre_stats, on='main_genre', how='left')

    # Lógica de ajuste con control total de errores
    def calculate_adjustment(row):
        # Si el Rating ya existe y es válido, lo dejamos
        if pd.notna(row['Rating']):
            return row['Rating']
        
        # --- Si el Rating es NaN, empezamos la imputación ---
        
        # Seleccionamos la base (género o global)
        base_rating = row['genre_med_rating'] if pd.notna(row['genre_med_rating']) else global_med_rating
        base_plays = row['genre_med_plays'] if pd.notna(row['genre_med_plays']) else global_med_plays
        
        # Verificamos que los Plays del juego sean un número
        current_plays = row['Plays'] if pd.notna(row['Plays']) else 0
        
        # Aplicamos el bonus/penalización
        if current_plays > base_plays:
            final_rating = base_rating + 0.2
        elif current_plays < base_plays:
            final_rating = base_rating - 0.2
        else:
            final_rating = base_rating
            
        return final_rating

    df['Rating'] = df.apply(calculate_adjustment, axis=1)
    
    df['Rating'] = df['Rating'].fillna(global_med_rating)

    cols_to_drop = ['main_genre', 'genre_med_rating', 'genre_med_plays']
    df = df.drop(columns=[c for c in cols_to_drop if c in df.columns])
    
    return df