import json
import os
from datetime import datetime
from services.data_loader import load_csv

MODEL_DIR = "models"
os.makedirs(MODEL_DIR, exist_ok=True)

def train_model(csv_path):
    """
    Simula o treinamento de um modelo de machine learning.
    Aqui futuramente será implementada a lógica real (scikit-learn, etc).
    """
    if not os.path.exists(csv_path):
        raise FileNotFoundError("Arquivo CSV não encontrado para treinamento.")

    df = load_csv(csv_path)

    # (aqui futuramente: divisão treino/teste, fit, etc.)
    stats = {
        "num_samples": len(df),
        "num_features": len(df.columns),
        "columns": list(df.columns),
        "timestamp": datetime.now().isoformat(),
        "status": "modelo treinado (simulação)"
    }

    # salva o “modelo” simulado (metadados)
    model_path = os.path.join(MODEL_DIR, "trained_model_info.json")
    with open(model_path, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=4, ensure_ascii=False)

    return stats
