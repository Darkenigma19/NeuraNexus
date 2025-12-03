from . import research_agent, developer_agent, impact_agent
from utils.graph_builder import save_finding
import time 

def handle_task(prompt):
    trace = []
    start = time.time()

    # Phase 1: Research
    research_out = research_agent.handle_research_query(prompt)
    trace.append({
        "agent": "Research Agent",
        "out": research_out
    })
    # save to graph (topic , summary)
    try:
        save_finding(topic=prompt, 
                    finding=research_out.get("summary", "(no summary)"), 
                    agent="Research Agent", 
                    source=research_out.get("source"),
                    confidence=research_out.get("confidence", 0)
                    )
    except Exception as e:
        print(f"Failed to save research finding: {e}")

    # Phase 2: Impact Analysis
    impact_out = impact_agent.handle_impact_task(prompt)
    trace.append({
        "agent": "Impact Agent",
        "out": impact_out
    })
    try:
        save_finding(topic=prompt, 
                    finding=impact_out.get("insight", "(no insight)"), 
                    agent="Impact Agent", 
                    source=impact_out.get("source"),
                    confidence=impact_out.get("confidence", 0)
                    )
    except Exception as e:
        print(f"Failed to save impact finding: {e}")

    # Phase 3: Developer phase: generate visualization code/snippet
    dev_out = developer_agent.generate_visualization_code(impact_out)
    trace.append({
        "agent": "Developer Agent",
        "out": dev_out
    })
    try:
        save_finding(topic=prompt, 
                    finding=dev_out.get("description", "(no description)"), 
                    agent="Developer Agent", 
                    source="auto-generated",
                    confidence=dev_out.get("confidence", 0)
                    )
    except Exception as e:
        print(f"Failed to save developer finding: {e}")

    total_time = time.time() - start
    planner_reasoning = [
        f"Planner started task at {start}",
        "Ran Research Agent",
        "Ran Impact Agent",
        "Ran Developer Agent",
        f"Total time: {total_time:.2f}s"
    ]

    return {
    "planner_reasoning": planner_reasoning,
    "result": {
        "research": research_out,
        "impact": impact_out,
        "developer": dev_out,
        "agent_chain": ["research", "impact", "developer"]
    },
    "status":"success"
}