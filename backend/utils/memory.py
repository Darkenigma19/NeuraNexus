"""
Simple JSON memory logger for agent interactions and last trace save.
"""

import json 
import os
from datetime import datetime

BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR,"..","data")
os.makedirs(DATA_DIR,exist_ok=True)
MEMORY_FILE = os.path.join(DATA_DIR,"agent_memory.json")
LAST_TRACE_FILE = os.path.join(DATA_DIR,"last_trace.json")

def log_interaction(agent , prompt, output):
    entry = {
        "time": datetime.utcnow().isoformat(),
        "agent": agent,
        "prompt": prompt,
        "output": output
    }
    items = []
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE,"r") as f:
                items = json.load(f)
        except Exception as e:
            print(f"Failed to load memory: {e}")
            items = []
    items.append(entry)
    try:
        with open(MEMORY_FILE,"w") as f:
            json.dump(items,f,indent=2)
    except Exception as e:
        print(f"Failed to save memory: {e}")

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE,"r") as f:
                return json.load(f)
                
        except Exception as e:
            print(f"Failed to load memory: {e}")
            return []
    return []

def save_last_trace(trace):
    try:
        with open(LAST_TRACE_FILE,"w") as f:
            json.dump(trace,f,indent=2)
    except Exception as e:
        print(f"Failed to save last trace: {e}")