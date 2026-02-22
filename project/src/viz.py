import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid")

# 1. RELACIÓN (Q1)
def plot_backlog_vs_rating(df):
    plt.figure(figsize=(10, 6))

    correlation = df['Backlogs'].corr(df['Rating'])
    
    sns.regplot(x='Backlogs', y='Rating', data=df, 
                scatter_kws={'alpha':0.3, 'color':'teal'}, 
                line_kws={'color':'red'})
    
    plt.title('Relación entre Interés (Backlogs) y Puntuación (Rating)', fontsize=14, pad=20)
    
    texto = (f"Interpretación: Existe una correlación positiva moderada (r = {correlation:.2f}).\n"
             "Los juegos con más 'hype' tienden a confirmar su calidad con ratings más altos,\n"
             "aunque la dispersión aumenta en títulos con menos seguidores.")
    
    plt.figtext(0.5, -0.05, texto, ha="center", fontsize=10, 
                bbox={"facecolor":"orange", "alpha":0.2, "pad":5})
    
    plt.xlabel('Usuarios interesados', fontsize=12)
    plt.ylabel('Valoración', fontsize=12)
    plt.show()

# 2. TEMPORAL (Q2)
def plot_top_genres_per_decade(df):
    df_exploded = df.explode('Genres')
    decades = ['1990s', '2000s', '2010s', '2020s']
    df_filt = df_exploded[df_exploded['decade'].isin(decades)]
    
    plt.figure(figsize=(10, 6))
    sns.countplot(y='decade', hue='Genres', data=df_filt, 
                  hue_order=df_filt['Genres'].value_counts().iloc[:5].index, palette='viridis')
    
    plt.title('Evolución Temporal de los Géneros más Populares por Década', fontsize=14, pad=20)
    
    texto = "Interpretación: La industria ha mutado de un mercado centrado en los juegos RPG y plataformeros en los 90\na uno dominado por la aventura y el auge de los juegos Indie en la actualidad."
    plt.figtext(0.5, -0.05, texto, ha="center", fontsize=10, bbox={"facecolor":"orange", "alpha":0.2, "pad":5})
    
    plt.xlabel('Cantidad de Juegos', fontsize=12)
    plt.ylabel('Década', fontsize=12)
    
    plt.legend(title='Géneros', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.show()

# 3. DISTRIBUCIÓN (Q3)
def plot_rating_by_team_size(df):
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='team_size_type', y='Rating', data=df, palette='Set2',
                order=['Solo/Indie', 'Medium', 'Large/AAA'])
    plt.title('Distribución de Calidad según Tamaño del Equipo', fontsize=14, pad=20)
    
    texto = "Interpretación: El talento no es exclusivo del presupuesto: los equipos pequeños\nigualan la mediana de calidad de las grandes producciones AAA."
    plt.figtext(0.5, -0.05, texto, ha="center", fontsize=10, bbox={"facecolor":"orange", "alpha":0.2, "pad":5})
    
    plt.xlabel('Tamaño del Equipo', fontsize=12)
    plt.ylabel('Valoración', fontsize=12)
    
    plt.show()

# 4. COMPARACIÓN (Q4)
def plot_monthly_seasonality(df):
    plt.figure(figsize=(10, 6))
    monthly_wishlist = df.groupby('month')['Wishlist'].mean()
    
    sns.barplot(x=monthly_wishlist.index, y=monthly_wishlist.values, color='#85C1E9')
    plt.title('Deseo Acumulado (Wishlist) por Mes de Lanzamiento', fontsize=14, pad=20)
    
    texto = "Interpretación: Los datos desmienten el mito navideño. El mayor volumen de 'Wishlist'\nse concentra en el primer semestre (Feb-Mayo), sugiriendo que el interés del usuario\ncore es independiente de las campañas comerciales de fin de año."
    
    plt.figtext(0.5, -0.05, texto, ha="center", fontsize=10, 
                bbox={"facecolor":"orange", "alpha":0.2, "pad":5})
    
    plt.xticks(range(0, 12), ['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'])
    
    plt.xlabel('Mes de Lanzamiento', fontsize=12)
    plt.ylabel('Media de Wishlist por Juego', fontsize=12)
    plt.show()