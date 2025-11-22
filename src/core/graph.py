from langgraph.graph import StateGraph, END
from src.models.schemas import AgentState
from src.agents.agents import (
    structural_agent, cultural_agent, financial_agent, risk_agent, 
    readiness_agent, evaluator_node, synthesis_node
)

def create_graph():
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("structural", structural_agent)
    workflow.add_node("cultural", cultural_agent)
    workflow.add_node("financial", financial_agent)
    workflow.add_node("risk", risk_agent)
    workflow.add_node("readiness", readiness_agent)
    workflow.add_node("evaluator", evaluator_node)
    workflow.add_node("synthesis", synthesis_node)

    # Define edges
    # Parallel execution of analysts
    workflow.set_entry_point("structural")
    
    # We can run these in parallel or sequence. For simplicity in this prototype, 
    # we'll chain them, but in a real scenario, they'd be parallel branches.
    # Let's try a fan-out pattern if LangGraph supports it easily, otherwise sequential.
    # Sequential for now to ensure state updates are clean.
    
    workflow.add_edge("structural", "cultural")
    workflow.add_edge("cultural", "financial")
    workflow.add_edge("financial", "risk")
    workflow.add_edge("risk", "readiness")
    workflow.add_edge("readiness", "evaluator")
    
    # Conditional edge based on evaluator
    def check_evaluation(state: AgentState):
        # Handle dict state (TypedDict)
        report = state.get('evaluator_report')
        is_valid = report.is_valid if report else False

        if is_valid:
            return "synthesis"
        else:
            # In a real loop, we'd go back to fix things. 
            # Here, we proceed to synthesis but maybe with a warning flag, 
            # or just end. Let's proceed to synthesis to generate the report anyway.
            return "synthesis"

    workflow.add_conditional_edges(
        "evaluator",
        check_evaluation,
        {
            "synthesis": "synthesis"
        }
    )
    
    workflow.add_edge("synthesis", END)

    return workflow.compile()
