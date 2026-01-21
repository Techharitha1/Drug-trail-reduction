import warnings
warnings.filterwarnings("ignore")

import os
import json
import joblib
import pandas as pd
import numpy as np
import requests

from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
from flask_cors import CORS

# ======================================================
# CONFIG
# ======================================================
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"csv", "xlsx"}

TRIAL_MODEL_PATH = "model_data/final_trial_failure_model_layer4.pkl"
SCALER_PATH = "model_data/final_trial_failure_scaler_layer4.pkl"
FEATURES_PATH = "model_data/final_trial_failure_features_layer4.pkl"

# 🔐 PERPLEXITY CONFIG
PERPLEXITY_API_KEY = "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"
PERPLEXITY_URL = "https://api.perplexity.ai/chat/completions"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ======================================================
# LOAD MODELS (ONCE AT STARTUP)
# ======================================================
model = joblib.load(TRIAL_MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
FEATURE_COLS = joblib.load(FEATURES_PATH)

# ======================================================
# FLASK APP
# ======================================================
app = Flask(__name__)
CORS(app)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ======================================================
# HELPERS
# ======================================================
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def enrich_missing_features(df, feature_cols):
    phase_map = {
        "phase 1": 1,
        "phase 2": 2,
        "phase 3": 3,
        "phase 4": 4,
        "Phase I": 1,
        "Phase II": 2,
        "Phase III": 3,
        "Phase IV": 4,
    }

    if "phase_num" in feature_cols and "phase" in df.columns:
        df["phase_num"] = (
            df["phase"]
            .astype(str)
            .str.lower()
            .map(phase_map)
            .fillna(0)
        )

    for col in feature_cols:
        if col not in df.columns:
            df[col] = 0.0

    return df


def build_payload_easy(row):
    return {
        "trial_id": str(row.get("nctid", "UNKNOWN")),
        "phase": str(row.get("phase", "UNKNOWN")),
        "num_drugs": int(row.get("num_drugs", 0)),
        "num_diseases": int(row.get("num_diseases", 0)),
        "toxicity_profile": {
            "mean": round(float(row.get("tox_mean", 0)), 3),
            "max": round(float(row.get("tox_max", 0)), 3),
            "std": round(float(row.get("tox_std", 0)), 3),
            "high_toxicity_fraction": round(float(row.get("high_tox_frac", 0)), 2)
        },
        "predicted_failure_risk_percent": round(
            float(row["final_failure_prob"]) * 100, 2
        )
    }


# ======================================================
# LAYER 6 — LLM EXPLAINABILITY (PERPLEXITY)
# NOTE: Function name kept SAME to avoid breaking backend
# ======================================================
def ask_gemini(payload):
    prompt = f"""
You are a senior pharmaceutical clinical-trial risk analyst.

Explain WHY this trial is predicted to have the given failure risk.
Use ONLY the provided data.
Do NOT invent facts.
Do NOT re-predict.

Provide:
1. Key risk drivers
2. Scientific interpretation
3. Actionable recommendations

DATA:
{json.dumps(payload, indent=2)}
"""

    response = requests.post(
        PERPLEXITY_URL,
        headers={
            "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "sonar-pro",
            "messages": [
                {
                    "role": "system",
                    "content": "You are an expert in clinical trials, pharmacology, and drug safety."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2,
            "max_tokens": 900
        },
        timeout=30
    )

    response.raise_for_status()
    data = response.json()

    return data["choices"][0]["message"]["content"]


# ======================================================
# ROUTE 1 — EXCEL / CSV PREDICTION
# ======================================================
@app.route("/predict_excel", methods=["POST"])
def predict_excel():
    if "file" not in request.files:
        return jsonify({"status": "error", "message": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"status": "error", "message": "Empty filename"}), 400

    if not allowed_file(file.filename):
        return jsonify({"status": "error", "message": "Unsupported file format"}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    if filename.endswith(".csv"):
        df = pd.read_csv(filepath)
    else:
        df = pd.read_excel(filepath)

    df = enrich_missing_features(df, FEATURE_COLS)

    X = df[FEATURE_COLS].fillna(0)
    X_scaled = scaler.transform(X)
    df["final_failure_prob"] = model.predict_proba(X_scaled)[:, 1]

    results = []

    for _, row in df.iterrows():
        payload = build_payload_easy(row)
        try:
            explanation = ask_gemini(payload)
        except Exception as e:
            explanation = f"Explanation generation failed: {str(e)}"

        results.append({
            "nctid": payload["trial_id"],
            "failure_risk_percent": payload["predicted_failure_risk_percent"],
            "explanation": explanation
        })

    return jsonify({
        "status": "success",
        "num_trials": len(results),
        "results": results
    })


# ======================================================
# ROUTE 2 — SIMPLE JSON INPUT
# ======================================================
@app.route("/predict", methods=["POST"])
def predict_simple():
    data = request.get_json()

    if not data:
        return jsonify({"status": "error", "message": "JSON body required"}), 400

    try:
        nctid = data.get("nctid", "USER_TRIAL")
        phase = data["phase"]
        num_drugs = int(data["num_drugs"])
        num_diseases = int(data["num_diseases"])
        toxicity = data["toxicity"]
    except KeyError as e:
        return jsonify({"status": "error", "message": f"Missing field: {str(e)}"}), 400

    tox_values = np.array(toxicity, dtype=float)
    tox_mean = float(np.mean(tox_values))
    tox_max = float(np.max(tox_values))
    tox_std = float(np.std(tox_values))
    high_tox_frac = float(np.mean(tox_values > 0.7))

    df = pd.DataFrame([{
        "nctid": nctid,
        "phase": phase,
        "num_drugs": num_drugs,
        "num_diseases": num_diseases,
        "tox_mean": tox_mean,
        "tox_max": tox_max,
        "tox_std": tox_std,
        "high_tox_frac": high_tox_frac
    }])

    df = enrich_missing_features(df, FEATURE_COLS)

    X = df[FEATURE_COLS].fillna(0)
    X_scaled = scaler.transform(X)
    df["final_failure_prob"] = model.predict_proba(X_scaled)[:, 1]

    payload = build_payload_easy(df.iloc[0])

    try:
        explanation = ask_gemini(payload)
    except Exception as e:
        explanation = f"Explanation generation failed: {str(e)}"

    return jsonify({
        "status": "success",
        "nctid": nctid,
        "failure_risk_percent": payload["predicted_failure_risk_percent"],
        "explanation": explanation
    })


# ======================================================
# ENTRY POINT
# ======================================================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
