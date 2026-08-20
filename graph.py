from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from schemas import State

def process_intent(state: State) -> State:
    """Simulates AI agent processing customer intent."""
    return state

def execute_action(state: State) -> State:
    """Executes action only after human review."""
    if state.pending_refund and state.pending_refund.approved:
        state.status = "completed_approved"
    else:
        state.status = "completed_rejected"
    return state

workflow = StateGraph(State)
workflow.add_node("process", process_intent)
workflow.add_node("execute", execute_action)

workflow.set_entry_point("process")
workflow.add_edge("process", "execute")
workflow.add_edge("execute", END)

checkpointer = MemorySaver()
app_graph = workflow.compile(
    checkpointer=checkpointer, 
    interrupt_before=["execute"]
)
