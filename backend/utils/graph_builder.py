"""
Graph builder using NetworkX + JSON persistence.
If you want Neo4j later, swap implementation here.
"""
import networkx as nx
import os
import json
from datetime import datetime

BASE_DIR = os.path.join(__file__)
DATA_DIR = os.path.join(BASE_DIR,"..","data")
os.makedirs(DATA_DIR,exist_ok=True)
GRAPH_PATH = os.path.join(DATA_DIR,"graph.json")

# load or init graph
if os.path.exists(GRAPH_PATH):
    try:
        with open(GRAPH_PATH,"r") as f:
            saved = json.load(f)
            G = nx.node_link_graph(saved)
    except Exception as e:
        print(f"Failed to load graph: {e}")
        G = nx.DiGraph()

else:
    G = nx.DiGraph()

def _node_id(prefix, text):
    # simple stable id
    return f"{prefix}:{abs(hash(text))%(10**8)}"

def save_finding(topic, finding , agent, source=None, confidence=None):
    node_topic = _node_id("topic", topic)
    node_find = _node_id("finding", finding)
    node_agent = _node_id("agent", agent)
    
    now = datatime.utcnow().isoformat()

    # add nodes with metadata
    G.add_node(node_topic, type="topic", text=topic)
    G.add_node(node_find, type="finding", text=finding , source=source, confidence=confidence, created_at=now)
    G.add_node(node_agent, type="agent", name=agent)

    # relationships
    G.add_edge(node_topic, node_find, relation="RELATES_TO")
    G.add_edge(node_find, node_agent, relation="CREATED_BY")

    # persist
    _persist()

def _persist():
    try:
        data = nx.node_link_data(G)
        with open(GRAPH_PATH,"w") as f:
            json.dump(data,f,indent=2)
    except Exception as e:
        print(f"Failed to persist graph: {e}")

def graph_to_json():
    try:
        data = nx.node_link_data(G)
        # convert nodes to simpler list for frontend
        nodes = []
        links = []
        for i,n in enumerate(data.get("nodes",[])):
            nd = n.copy()
            nd["id"] = nd.get("id",f"node_{i}")
            nodes.append(nd)
        for link in data.get("links",[]):
            links.append({"source": link.get("source"), "target": link.get("target"), "relation": link.get("relation")})
        return {"nodes": nodes, "links": links}
    except Exception as e:
        print(f"Failed to convert graph to JSON: {e}")
        return {"nodes": [], "links": [],"error": str(e)}