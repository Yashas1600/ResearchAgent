"""
Agent State Schema - The "Brain" of the Research Agent

This defines the complete memory structure that evolves as the agent works.
State flows through each agent, getting updated at every step.
"""

from typing import TypedDict, List, Literal, Optional, Annotated
from operator import add


# ==============================================================================
# DATA MODELS - Individual components of state
# ==============================================================================

class Paper(TypedDict):
    """Represents a single research paper"""
    paper_id: str
    title: str
    abstract: str
    authors: List[str]
    year: int
    url: str
    citation_count: int
    relevance_score: Optional[float]  # Added during filtering


class Claim(TypedDict):
    """Represents an extracted claim/finding from a paper"""
    claim_text: str
    paper_id: str
    paper_title: str
    context: str  # Surrounding text for context
    section: str  # Which part of our paper this supports (intro, background, etc.)


class Section(TypedDict):
    """A section of the generated paper"""
    title: str
    content: str
    claims_used: List[str]  # IDs of claims cited in this section


# ==============================================================================
# MAIN STATE SCHEMA
# ==============================================================================

class ResearchAgentState(TypedDict):
    """
    Complete agent state - evolves through the entire pipeline.

    This is what makes it an AGENT, not just an LLM:
    - Persists across multiple steps
    - Agents read it, modify it, and pass it forward
    - Enables conditional logic and iteration
    """

    # ==================== INPUT ====================
    topic: str  # Original research topic

    # ==================== PLANNING PHASE ====================
    research_plan: str  # High-level plan: "I will explore X, Y, Z aspects..."
    search_queries: List[str]  # ["transformers architecture", "attention mechanism", ...]
    paper_outline: List[str]  # ["Introduction", "Background", "Methodology", ...]

    # ==================== RETRIEVAL PHASE ====================
    papers: Annotated[List[Paper], add]  # All retrieved papers (grows over iterations)
    papers_needed: int  # Threshold: how many papers to collect
    retrieval_iteration: int  # Track how many times we've searched

    # ==================== FILTERING PHASE ====================
    filtered_papers: List[Paper]  # Top N most relevant papers

    # ==================== EXTRACTION PHASE ====================
    claims: Annotated[List[Claim], add]  # All extracted claims (grows as we process papers)

    # ==================== WRITING PHASE ====================
    sections: List[Section]  # Generated paper sections
    full_paper: str  # Combined final output

    # ==================== CRITIQUE & REVISION PHASE ====================
    critique: str  # Agent's self-assessment
    revision_suggestions: List[str]  # Specific improvements to make
    revision_count: int  # How many times we've revised
    max_revisions: int  # Stop after this many

    # ==================== CONTROL FLOW ====================
    current_step: Literal[
        "planning",
        "retrieval",
        "filtering",
        "extraction",
        "writing",
        "critique",
        "revision",
        "done"
    ]

    # ==================== LOGGING ====================
    step_history: Annotated[List[str], add]  # Track what happened: ["Planning completed", "Retrieved 10 papers", ...]


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================

def create_initial_state(topic: str, papers_needed: int = 10, max_revisions: int = 2) -> ResearchAgentState:
    """Initialize state for a new research task"""
    return {
        "topic": topic,
        "research_plan": "",
        "search_queries": [],
        "paper_outline": [],
        "papers": [],
        "papers_needed": papers_needed,
        "retrieval_iteration": 0,
        "filtered_papers": [],
        "claims": [],
        "sections": [],
        "full_paper": "",
        "critique": "",
        "revision_suggestions": [],
        "revision_count": 0,
        "max_revisions": max_revisions,
        "current_step": "planning",
        "step_history": []
    }


def print_state_summary(state: ResearchAgentState) -> None:
    """Debug helper - print current state"""
    print("\n" + "="*70)
    print("AGENT STATE SUMMARY")
    print("="*70)
    print(f"Topic: {state['topic']}")
    print(f"Current Step: {state['current_step']}")
    print(f"Papers Retrieved: {len(state['papers'])}")
    print(f"Papers Filtered: {len(state['filtered_papers'])}")
    print(f"Claims Extracted: {len(state['claims'])}")
    print(f"Sections Written: {len(state['sections'])}")
    print(f"Revision Count: {state['revision_count']}/{state['max_revisions']}")
    print(f"\nStep History:")
    for step in state['step_history']:
        print(f"  - {step}")
    print("="*70 + "\n")
