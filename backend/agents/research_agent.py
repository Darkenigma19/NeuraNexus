"""
Research Agent - retrieves simple summaries via DuckDuckGo Instant Answer API.
Fallback to cached/sample summaries when API fails.
"""

import requests
import html
import os

SAMPLE_SUMMARIES = {
    "ai education": "AI is being used to personalize learning, automate grading, and analyze student performance.",
    "climate change": "Climate change research focuses on mitigation, adaptation, and impacts across sectors."
}

def _fetch_ddg(query:str):
    try:
        url="https://api.duckduckgo.com/"
        params={
            "q": query,
            "format": "json",
            "no_redirect": 1,
            "no_html": 1,
            "skip_disambig": 1
        }
        r = requests.get(url, params=params, timeout=5)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print(f"DDG API request failed: {e}")
        return None
    
def handle_research_query(prompt):
    q = prompt[:200]  # limit query length
    data = _fetch_ddg(q)
    if data:
        summary = data.get("AbstractText") or data.get("Answer") or "No summary available."
        source = data.get("AbstractURL") or data.get("AnswerType") or "DuckDuckGo"
        # sanitize
        summary = html.unescape(summary) if summary else "No summary available."
        if not summary:
            summary = "No summary available."
            related = [t.get("Text") for t in data.get("RelatedTopics", [])[:4]]
            return {"agent":"Research Agent", "summary": summary, "related": related, "source": source, "confidence": 0.6}
        return {"agent":"Research Agent", "summary": summary, "related": [], "source": source, "confidence": 0.75}
    # fallback to sample
    key = "ai education" if "education" in prompt.lower() else "climate change"
    return {"agent":"Research Agent", "summary": SAMPLE_SUMMARIES.get(key, "Simulated research summary."), "related": [], "source":"sample", "confidence":0.5}