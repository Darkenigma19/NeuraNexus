import os

# Graph backend: 'networkx' or 'neo4j' (if you implement neo4j version)
GRAPH_BACKEND = os.getenv("NN_GRAPH_BACKEND", "networkx")

# If using Neo4j, set these env vars:
NEO_URI = os.getenv("NEO_URI", "bolt://localhost:7687")
NEO_USER = os.getenv("NEO_USER", "neo4j")
NEO_PASS = os.getenv("NEO_PASS", "test")

# API keys (if later)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
