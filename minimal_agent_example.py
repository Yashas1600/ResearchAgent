"""
Minimal AI Agent Example - Core Concepts Demo

This demonstrates:
1. Agent State (persistent memory)
2. Agent Functions (stateful transformations)
3. Conditional Logic (decision-making)
4. Orchestration Loop (coordinating agents)

Run: python minimal_agent_example.py
"""

from typing import TypedDict, Literal, List
import json


# ============================================================================
# 1. DEFINE STATE SCHEMA
# ============================================================================
class SimpleResearchState(TypedDict):
    """The agent's memory - evolves as it works"""
    topic: str
    papers_collected: List[str]
    papers_needed: int
    summary: str
    current_step: Literal["collect", "summarize", "done"]
    iteration: int


# ============================================================================
# 2. DEFINE AGENT FUNCTIONS (each transforms state)
# ============================================================================

def collect_papers_agent(state: SimpleResearchState) -> SimpleResearchState:
    """Simulates retrieving papers (in real version, calls API)"""
    print(f"\n🔍 COLLECTING PAPERS for topic: '{state['topic']}'")

    # Simulate finding papers (in real version: call Semantic Scholar API)
    mock_papers = [
        f"Paper about {state['topic']} - Part {len(state['papers_collected']) + 1}",
        f"Another study on {state['topic']} - Part {len(state['papers_collected']) + 2}",
    ]

    # Update state
    state["papers_collected"].extend(mock_papers)
    print(f"   Found {len(mock_papers)} papers (total: {len(state['papers_collected'])})")

    # Decision: have we collected enough?
    if len(state["papers_collected"]) >= state["papers_needed"]:
        state["current_step"] = "summarize"
        print("   ✓ Enough papers collected, moving to summarization")
    else:
        state["current_step"] = "collect"  # Loop back
        print(f"   ↻ Need {state['papers_needed'] - len(state['papers_collected'])} more papers")

    state["iteration"] += 1
    return state


def summarize_agent(state: SimpleResearchState) -> SimpleResearchState:
    """Simulates generating a summary (in real version, calls LLM)"""
    print(f"\n📝 SUMMARIZING {len(state['papers_collected'])} papers")

    # Simulate LLM call (in real version: call Claude/GPT)
    papers_list = "\n".join([f"- {p}" for p in state["papers_collected"]])
    summary = f"""Research Summary on '{state['topic']}':

Based on {len(state['papers_collected'])} papers:
{papers_list}

Key Findings:
- This topic is important
- Multiple studies confirm relevance
- Future work needed

(This is a simulated summary - in the real agent, an LLM would analyze actual papers)
"""

    # Update state
    state["summary"] = summary
    state["current_step"] = "done"
    state["iteration"] += 1

    print("   ✓ Summary generated")
    return state


# ============================================================================
# 3. DECISION ROUTER (decides which agent to run next)
# ============================================================================

def route_next_step(state: SimpleResearchState):
    """Determines which agent should run next based on current state"""
    step = state["current_step"]

    if step == "collect":
        return collect_papers_agent
    elif step == "summarize":
        return summarize_agent
    elif step == "done":
        return None  # Signals completion
    else:
        raise ValueError(f"Unknown step: {step}")


# ============================================================================
# 4. ORCHESTRATION LOOP (the main agent loop)
# ============================================================================

def run_agent(topic: str, papers_needed: int = 5):
    """Main agent loop - coordinates all steps until completion"""

    # Initialize state
    state: SimpleResearchState = {
        "topic": topic,
        "papers_collected": [],
        "papers_needed": papers_needed,
        "summary": "",
        "current_step": "collect",
        "iteration": 0
    }

    print("="*70)
    print("🤖 RESEARCH AGENT STARTED")
    print("="*70)
    print(f"Topic: {topic}")
    print(f"Goal: Collect {papers_needed} papers and summarize")

    # Main loop
    max_iterations = 20  # Safety limit
    while state["current_step"] != "done" and state["iteration"] < max_iterations:
        # Decide which agent to run
        next_agent = route_next_step(state)

        if next_agent is None:
            break

        # Run the agent (it updates state)
        state = next_agent(state)

    # Final output
    print("\n" + "="*70)
    print("✅ AGENT COMPLETED")
    print("="*70)
    print(state["summary"])
    print(f"\nTotal iterations: {state['iteration']}")

    return state


# ============================================================================
# 5. RUN THE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    # Try it out!
    final_state = run_agent(
        topic="Transformers in Natural Language Processing",
        papers_needed=6  # Will need 3 collection rounds (2 papers each)
    )

    # You can inspect the final state
    print("\n" + "="*70)
    print("📊 FINAL STATE (what the agent remembers):")
    print("="*70)
    print(json.dumps({
        "topic": final_state["topic"],
        "papers_count": len(final_state["papers_collected"]),
        "current_step": final_state["current_step"],
        "iterations": final_state["iteration"]
    }, indent=2))
