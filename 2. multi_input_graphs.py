from langgraph.graph import StateGraph
from typing import TypedDict,List

class AgentState (TypedDict): #state schema 
    name : str
    values : List[int]
    result: str

def process_values(state: AgentState) -> AgentState:
    """ this fucntion handles multiple inputs"""
    state['result'] = f"Hey there {state['name']}! Your sum = {sum(state['values'])}"
    return state

#creating graph
graph = StateGraph(AgentState)

graph.add_node("process_result",process_values)
graph.set_entry_point("process_result")
graph.set_finish_point("process_result")

app = graph.compile()
answer = app.invoke({"values":[1,2,3,4], "name": "Bob"})
print(answer["result"])
#print(answer)