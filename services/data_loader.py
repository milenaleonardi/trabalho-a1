import pandas as pd

def load_csv(filepath):
    try:
        df = pd.read_csv(filepath)
        if df.empty:
            raise ValueError("O arquivo CSV está vazio.")
        return df
    except Exception as e:
        raise ValueError(f"Erro ao ler CSV: {e}")


