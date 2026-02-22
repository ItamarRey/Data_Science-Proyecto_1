from src.io import load_csv, save_csv
from src.cleaning import clean_data
from src.features import create_features

def main():
    # 1. Carga
    df = load_csv("data/raw/games.csv")
    
    # 2. Limpieza y Transformación
    df_clean = clean_data(df)
    df_final = create_features(df_clean)
    
    # 3. Exportación
    save_csv(df_final, "data/processed/games_processed.csv")
    print("Pipeline ejecutado con éxito.")

if __name__ == "__main__":
    main()