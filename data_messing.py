import pandas as pd
import numpy as np
import random

# 1. Cargar el original
df = pd.read_csv('./project/data/raw/games_raw.csv')

# --- SABOTAJE 1: Inyectar Nulos (NaN) ---
# Vamos a poner un 10% de nulos en columnas críticas
cols_to_null = ['Rating', 'Team', 'Release Date', 'Summary']
for col in cols_to_null:
    df.loc[df.sample(frac=0.1).index, col] = np.nan

# --- SABOTAJE 2: Inconsistencia de Strings ---
# En Genres, vamos a poner algunos en minúsculas, otros con espacios extra
def mess_up_genres(gen_list):
    if isinstance(gen_list, str) and 'RPG' in gen_list:
        r = random.random()
        if r < 0.3: return gen_list.replace('RPG', ' rpg ') # Minúsculas y espacios
        if r < 0.6: return gen_list.replace('RPG', 'R.P.G.') # Puntos
    return gen_list

df['Genres'] = df['Genres'].apply(mess_up_genres)

# --- SABOTAJE 3: Ruido en números ---
# Algunas filas de 'Plays' o 'Wishlist' tendrán caracteres raros
def add_noise_to_numeric(val):
    if random.random() < 0.05: # 5% de error
        return f"approx {val}" 
    return val

df['Plays'] = df['Plays'].apply(add_noise_to_numeric)

# --- SABOTAJE 4: Outliers (Valores imposibles) ---
# Ratings mayores que 5 o fechas en el futuro
df.loc[df.sample(n=5).index, 'Rating'] = 99.0 
df.loc[df.sample(n=5).index, 'Release Date'] = 'Dec 12, 2099'

# 2. Guardar el dataset sucio
df.to_csv('games.csv', index=False)
print("¡Dataset ensuciado! Ahora tienes 'games.csv' listo para el proyecto.")