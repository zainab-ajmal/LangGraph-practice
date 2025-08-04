#main objective is handling multiple nodes in a graph
from typing import TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name:str
    age:int
    final:str

#creating 2 nodes
def first_node(state:AgentState)-> AgentState: #passing a state and returning an updated state
    state["final"] = f"Hi {state['name']}! "
    return state

def second_node(state:AgentState)-> AgentState:
    state["final"]= state["final"] + f" Your age is {state['age']}" #we concatenated it with the state[final] bcs we want the previous result too else it would be overwritten
    return state

graph = StateGraph(AgentState)
graph.add_node("first_node",first_node)
graph.add_node("second_node",second_node)

graph.set_entry_point("first_node")
graph.add_edge("first_node","second_node") #to create a link between the two nodes
graph.set_finish_point("second_node")

app = graph.compile()

result = app.invoke({"name":"bob","age":21})
print(result["final"])