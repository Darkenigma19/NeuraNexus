from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from agents import planner_agent
from utils.memory import log_interaction, load_memory, save_last_trace
from utils.graph_builder import graph_to_json
from utils.cache import get as cache_get, set as cache_set
import os
import json

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"status": "NeuraNexus Core Active"})

@app.route('/run', methods=['POST'])
def run_agent():
    data = request.json or {}
    user_prompt = data.get("prompt", "")
    if not user_prompt:
        return jsonify({"status": "error", "message": "prompt required"}), 400

    response = planner_agent.handle_task(user_prompt)
    # Log memory (append)
    try:
        trace = {
            "prompt": user_prompt,
            "planner_reasoning": response.get("planner_reasoning"),
            "result": response.get("result")
        }
        log_interaction("planner", user_prompt, response.get("result"))
        save_last_trace(trace)
    except Exception as e:
        print("Memory logging failed:", e)

    # Invalidate graph cache
    cache_set("graph", None)

    return jsonify(response)

@app.route('/graph', methods=['GET'])
def get_graph():
    cached = cache_get("graph")
    if cached:
        return jsonify(cached)
    # Return nodes + links JSON from graph builder
    data = graph_to_json()
    cache_set("graph", data)
    return jsonify(data)

@app.route('/export_report', methods=['GET'])
def export_report():
    # returns last_trace.json for download
    last_path = os.path.join(os.path.dirname(__file__), "data", "last_trace.json")
    if os.path.exists(last_path):
        return send_file(last_path, as_attachment=True)
    return jsonify({"status":"error","message":"No trace available"}), 404

@app.route('/memory', methods=['GET'])
def memory_view():
    mem = load_memory()
    return jsonify(mem)

if __name__ == '__main__':
    # Ensure data directory exists
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_dir, exist_ok=True)
    app.run(debug=True, port=5000, host="0.0.0.0")