import React, { useEffect, useRef, useState } from "react";
import ForceGraph2D from "react-force-graph-2d";
import type {
  ForceGraphMethods,
  NodeObject,
  LinkObject,
} from "react-force-graph-2d";
import axios from "axios";

interface GraphNode extends NodeObject {
  id: string;
  name?: string;
  text?: string;
  type?: string;
  source?: string;
  confidence?: number;
  created_at?: string;
  x?: number;
  y?: number;
  [key: string]: any;
}

interface GraphLink extends LinkObject {
  source: string | GraphNode;
  target: string | GraphNode;
  relation?: string;
}

interface GraphData {
  nodes: GraphNode[];
  links: GraphLink[];
}

interface GraphViewerProps {
  apiBase: string;
}

interface MemoryRun {
  time: string;
  prompt: string;
  output: any;
}

interface RecentRunsProps {
  apiBase: string;
}

const GraphViewer: React.FC<GraphViewerProps> = ({ apiBase }) => {
  const fgRef = useRef<ForceGraphMethods<GraphNode, GraphLink> | undefined>(
    undefined
  );
  const [data, setData] = useState<GraphData>({ nodes: [], links: [] });
  const [selected, setSelected] = useState<GraphNode | null>(null);
  const [loading, setLoading] = useState<boolean>(false);

  const fetchGraph = async (): Promise<void> => {
    setLoading(true);
    try {
      const res = await axios.get<GraphData>(`${apiBase}/graph`);
      // Normalize nodes: ensure id exists
      const nodes = (res.data.nodes || []).map((n: any) => ({
        id: n.id || n.name || n.text,
        ...n,
      }));
      const links = (res.data.links || []).map((l: any) => ({
        source: l.source,
        target: l.target,
        relation: l.relation,
      }));
      setData({ nodes, links });
    } catch (e) {
      console.error("Graph fetch failed", e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchGraph();
    const iv = setInterval(fetchGraph, 15 * 1000); // refresh
    return () => clearInterval(iv);
  }, []);

  const onNodeClick = (node: GraphNode): void => {
    setSelected(node);
    // center on node
    if (fgRef.current && node.x !== undefined && node.y !== undefined)
      fgRef.current.centerAt(node.x, node.y, 500);
  };

  return (
    <div style={{ display: "flex", gap: 12, height: "80vh" }}>
      <div
        style={{
          flex: 1,
          borderRadius: 8,
          overflow: "hidden",
          boxShadow: "0 6px 18px rgba(0,0,0,0.06)",
          background: "#fff",
          position: "relative",
        }}
      >
        {loading && (
          <div
            style={{
              position: "absolute",
              top: 10,
              right: 10,
              zIndex: 10,
              background: "#fff",
              padding: "4px 12px",
              borderRadius: 4,
              boxShadow: "0 2px 8px rgba(0,0,0,0.1)",
            }}
          >
            Loading...
          </div>
        )}
        <ForceGraph2D
          ref={fgRef}
          graphData={data}
          nodeLabel={(n) => `${n.id}\n${n.type || ""}`}
          nodeAutoColorBy="type"
          linkDirectionalArrowLength={3.5}
          linkDirectionalArrowRelPos={1}
          onNodeClick={onNodeClick}
          width={900}
          height={640}
        />
      </div>

      <div style={{ width: 420 }}>
        <div
          style={{
            padding: 12,
            background: "#fff",
            borderRadius: 8,
            boxShadow: "0 6px 18px rgba(0,0,0,0.04)",
          }}
        >
          <h3>Node Details</h3>
          {selected ? (
            <>
              <p>
                <strong>ID:</strong> {selected.id}
              </p>
              <p>
                <strong>Type:</strong> {selected.type}
              </p>
              {selected.name && (
                <p>
                  <strong>Name:</strong> {selected.name}
                </p>
              )}
              {selected.text && (
                <p>
                  <strong>Text:</strong> {selected.text}
                </p>
              )}
              {selected.source && (
                <p>
                  <strong>Source:</strong> {selected.source}
                </p>
              )}
              {selected.confidence !== undefined && (
                <p>
                  <strong>Confidence:</strong> {selected.confidence}
                </p>
              )}
              {selected.created_at && (
                <p>
                  <strong>Created:</strong> {selected.created_at}
                </p>
              )}
              <hr />
              <button
                onClick={(): void => {
                  navigator.clipboard.writeText(
                    JSON.stringify(selected, null, 2)
                  );
                }}
              >
                Copy JSON
              </button>
            </>
          ) : (
            <p>Click a node in the graph to view details and provenance.</p>
          )}
        </div>

        <div style={{ marginTop: 12 }}>
          <h4>Recent Runs</h4>
          <RecentRuns apiBase={apiBase} />
        </div>
      </div>
    </div>
  );
};

export default GraphViewer;

const RecentRuns: React.FC<RecentRunsProps> = ({ apiBase }) => {
  const [runs, setRuns] = useState<MemoryRun[]>([]);
  useEffect(() => {
    axios
      .get<MemoryRun[]>(`${apiBase}/memory`)
      .then((r) => setRuns((r.data || []).slice(-10).reverse()))
      .catch(() => {});
  }, [apiBase]);
  return (
    <div
      style={{
        maxHeight: 260,
        overflow: "auto",
        background: "#fff",
        padding: 8,
        borderRadius: 8,
      }}
    >
      {runs.length === 0 && <p>No runs yet.</p>}
      {runs.map((r: MemoryRun, i: number) => (
        <div key={i} style={{ borderBottom: "1px solid #eee", padding: 6 }}>
          <div style={{ fontSize: 12, color: "#555" }}>
            {new Date(r.time).toLocaleString()}
          </div>
          <div style={{ fontWeight: 600 }}>{r.prompt}</div>
          <div
            style={{
              fontSize: 12,
              color: "#777",
              whiteSpace: "nowrap",
              overflow: "hidden",
              textOverflow: "ellipsis",
            }}
          >
            {JSON.stringify(r.output).slice(0, 160)}
          </div>
        </div>
      ))}
    </div>
  );
};
