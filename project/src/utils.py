import pandas as pd

def validate_columns(df: pd.DataFrame, expected_columns: list):
    # Verifica que el DataFrame tenga todas las columnas necesarias antes de empezar el análisis.
    missing = [col for col in expected_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Faltan columnas críticas en el dataset: {missing}")
    print("✅ Validación de columnas: OK")
    return True

def validate_ratings(df: pd.DataFrame):
    # Verifica que los Ratings estén en el rango correcto (0 a 5).
    out_of_range = df[(df['Rating'] < 0) | (df['Rating'] > 5)]
    if not out_of_range.empty:
        print(f"⚠️ Aviso: Se encontraron {len(out_of_range)} filas con Ratings fuera de rango.")
    else:
        print("✅ Validación de rangos de Rating: OK")
    return True