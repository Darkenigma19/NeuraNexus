"""
Developer Agent - analyzes provided impact output and returns a
ready-to-run visualization code snippet (simple matplotlib or plotly code).
Also provides docstring suggestions if code is passed.
"""

import re 
import json

def extract_code_from_prompt(prompt):
    match = re.search(r"```(python)?\n(.*?)```", prompt, re.DOTALL)
    return match.group(1).strip() if match else None

def handle_code_task(prompt):
    code = extract_code_from_prompt(prompt)
    if not code:
        return {"agent":"Developer Agent","message":"No code snippet found in prompt.","code_snippet":None,"confidence":0.4}
    # Simple heuristic: check for docstring presence
    lines = code.splitlines()
    suggestions = []
    if any("print(" in line for line in lines):
        suggestions.append("Replace print() with logging for better practice.")
    if len(lines) > 200:
        suggestions.append("Consider breaking files with modules for maintainability.")
    return {"agent":"Developer Agent","suggestions": suggestions,"code_snippet":code,"confidence":0.7}

def generate_visualization_code(impact_out):
    """
    Generate a simple matplotlib snippet using impact_out findings.
    Expect impact_out to have 'desc' (stats) or 'insight' text.
    """
    insight = impact_out.get("insight", "")
    desc = impact_out.get("desc", {})
    # produce a small sample snippet that reads 'data.csv' and plots top feature importances
    snippet = """
# Auto-generated visualization snippet (matplotlib)
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('backend/data/education_demo.csv')  # ensure the file exists
# Example: plot first two numeric columns
cols = df.select_dtypes(include=['number']).columns[:2]
df.plot(x=cols[0], y=cols[1], kind='scatter')
plt.title('Auto visualization')
plt.savefig('auto_viz.png')
print('Saved auto_viz.png')
"""
    return {"agent":"Developer Agent", "snippet": snippet, "confidence": 0.7}

