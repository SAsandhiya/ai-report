from typing import TypedDict

from langgraph.graph import StateGraph,END

from agents.researcher import researcher
from agents.critic import critic
from agents.writer import writer
from agents.supervisor import supervisor



class ReportState(TypedDict):

    topic:str

    research_notes:str

    critique:str

    final_report:str

    next_agent:str




workflow=StateGraph(ReportState)



workflow.add_node(
    "supervisor",
    supervisor
)

workflow.add_node(
    "researcher",
    researcher
)

workflow.add_node(
    "critic",
    critic
)

workflow.add_node(
    "writer",
    writer
)



workflow.set_entry_point(
    "supervisor"
)



def route(state):

    return state["next_agent"]



workflow.add_conditional_edges(
    "supervisor",
    route,
    {
        "researcher":"researcher",
        "critic":"critic",
        "writer":"writer",
        "end":END
    }
)



workflow.add_edge(
    "researcher",
    "supervisor"
)


workflow.add_edge(
    "critic",
    "supervisor"
)


workflow.add_edge(
    "writer",
    "supervisor"
)



app=workflow.compile()