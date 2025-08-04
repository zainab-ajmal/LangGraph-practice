# objectives;
# 1. understanding and defining AgentState structure
# 2. creating node functions
# 3. setting up basic LangGraph structure
# 4. compile and invoke graph
# 5. understanding how data flows through a single node

from typing import Dict, TypedDict
from langgraph.graph import StateGraph

#creating AgentState

class AgentState(TypedDict): #our state schema
    message : str

#defining a node
def greeting_node(state: AgentState) -> AgentState:
    """Simple node that adds a greeting messaege to the state"""

    state['message'] = "Hey " + state ['message'] + ", how is your day going?"
    return state

#creating a graph
graph = StateGraph(AgentState)

#adding a node to graph
graph.add_node("greet_node",greeting_node) #(node_name,action that the node is going to perform)

#adding start and end nodes
graph.set_entry_point("greet_node") #(key), the name of the node to which we want to connect it to
graph.set_finish_point("greet_node")

app = graph.compile()
result = app.invoke({"message" : "Bob"})
print(result["message"])

#print(result)