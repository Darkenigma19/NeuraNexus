import json
from app import app

def test_home():
    client = app.test_client()
    r = client.get("/")
    assert r.status_code == 200
    j = r.get_json()
    assert j.get("status") == "NeuraNexus Core Active"

def test_run_no_prompt():
    client = app.test_client()
    r = client.post("/run", json={})
    assert r.status_code == 400

def test_run_with_prompt():
    client = app.test_client()
    r = client.post("/run", json={"prompt": "Analyze education outcomes"})
    assert r.status_code == 200
    j = r.get_json()
    assert j.get("status") == "success"

