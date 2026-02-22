import pandas as pd
from pathlib import Path

def load_csv(file_name: str) -> pd.DataFrame:
    """
    Carga el dataset de videojuegos buscando la carpeta data/raw 
    desde la raíz del proyecto.
    """
    root_path = Path(__file__).parent.parent
    file_path = root_path / "data" / "raw" / file_name
    
    if not file_path.exists():
        raise FileNotFoundError(f"No se encontró el archivo en: {file_path}")
        
    print(f"Cargando datos desde: {file_path}")
    return pd.read_csv(file_path)

def save_csv(df: pd.DataFrame, file_name: str):
    """
    Guarda el DataFrame procesado en la carpeta data/processed.
    Crea la carpeta si no existe.
    """
    root_path = Path(__file__).parent.parent
    output_dir = root_path / "data" / "processed"

    output_dir.mkdir(parents=True, exist_ok=True)
    
    file_path = output_dir / file_name
    df.to_csv(file_path, index=False)
    print(f"Datos guardados exitosamente en: {file_path}")