from flask import Flask, request, jsonify, send_file
from config import Config
from utils.file_utils import save_file
from services.data_loader import load_csv
from services.data_analysis import get_basic_stats
from services.visualization_service import generate_visualizations
from services.model_training import train_model
import os

app = Flask(__name__)
app.config.from_object(Config)

@app.route("/")
def index():
    return jsonify({
        "message": "API de Análise de Dados com Flask",
        "endpoints": {
            "/upload": "POST - envia um arquivo CSV para análise",
            "/analyze": "GET - exibe estatísticas e gráficos do último arquivo enviado"
        }
    })

# Guarda o último arquivo carregado em memória simples (poderia ser DB futuramente)
last_uploaded_file = None

@app.route("/upload", methods=["POST"])
def upload_file():
    global last_uploaded_file
    if "file" not in request.files:
        return jsonify({"error": "Nenhum arquivo enviado"}), 400

    file = request.files["file"]

    try:
        filepath = save_file(file, app.config["UPLOAD_FOLDER"])
        last_uploaded_file = filepath
        return jsonify({"message": "Arquivo enviado com sucesso", "path": filepath})
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/analyze", methods=["GET"])
def analyze():
    global last_uploaded_file
    if not last_uploaded_file or not os.path.exists(last_uploaded_file):
        return jsonify({"error": "Nenhum arquivo CSV disponível para análise"}), 400

    df = load_csv(last_uploaded_file)
    stats = get_basic_stats(df)
    plots = generate_visualizations(df, os.path.join("static", "plots"))

    return jsonify({
        "status": "ok",
        "arquivo_analisado": os.path.basename(last_uploaded_file),
        "estatisticas": stats,
        "graficos_gerados": list(plots.values())
    })


@app.route("/download/<path:filename>")
def download_plot(filename):
    filepath = os.path.join("static", "plots", filename)
    if os.path.exists(filepath):
        return send_file(filepath, as_attachment=True)
    return jsonify({"error": "Arquivo não encontrado"}), 404


@app.route("/train", methods=["POST"])
def train():
    global last_uploaded_file
    if not last_uploaded_file or not os.path.exists(last_uploaded_file):
        return jsonify({"error": "Nenhum arquivo CSV disponível para treinamento"}), 400

    try:
        model_info = train_model(last_uploaded_file)
        return jsonify({
            "message": "Treinamento concluído com sucesso!",
            "modelo": model_info
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
