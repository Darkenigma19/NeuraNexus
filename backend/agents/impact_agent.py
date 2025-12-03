"""
Impact Agent - performs EDA and a simple predictive model on a bundled CSV.
Saves findings with confidence and returns a structured insight.
"""

import pandas as pd
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from utils.graph_builder import save_finding

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "education_demo.csv")

def _load_demo():
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    # fallback: generate sample data
    return pd.DataFrame({
        "education_index": [0.6, 0.7, 0.8, 0.9, 0.65, 0.72],
        "health_index": [0.5, 0.65, 0.75, 0.85, 0.6, 0.7],
        "development_score": [50, 65, 78, 90, 60, 70]
    })

def handle_impact_task(prompt):
    df = _load_demo()
    # Basic EDA
    desc = df.describe().to_dict()
    numeric = df.select_dtypes(include=['number'])
    # Define traget heuristically
    if 'developemnt_score' in df.columns:
        target = 'developemnt_score'
        x = df.drop(columns=[target])
        y = df[target]
    else:
        # Pick last numeric column as target
        cols = numeric.columns.tolist()
        target = cols[-1]
        x = df.drop(columns=[target])
        y = df[target]

    # Simple model
    try:
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)
        model = RandomForestRegressor(n_estimators=50, random_state=42)
        model.fit(x_train, y_train)
        preds = model.predict(x_test)
        score = float(r2_score(y_test, preds))
        importance = sorted(zip(x.columns.tolist(),model.feature_importances_),key = lambda x: x[1], reverse=True)
        top_features = importance[:5]
        insight = f"Predicted {target} with R2={score:.3f}. Top features: {top_features}."
        # Save to graph for provenance
        try:
            save_finding(topic=prompt,finding=insight,agent="Impact Agent",source=os.path.basename(DATA_PATH),confidence=round(score,3))
        except Exception as e:
            print(f"Graph save error: {e}")

        return {"agent":"Impact Agent", "insight": insight, "desc": desc, "source": os.path.basename(DATA_PATH), "confidence": round(score,3)}
    except Exception as e:
        print(f"Impact analysis failed: {e}")
        return {"agent":"Impact Agent", "insight": "Impact analysis failed.", "desc": desc, "source": os.path.basename(DATA_PATH), "confidence": 0.0}

    