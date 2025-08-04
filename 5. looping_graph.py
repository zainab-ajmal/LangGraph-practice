from typing import TypedDict, List, Dict
from langgraph.graph import StateGraph, END, START
import random

class AgentState(TypedDict):
    name:str
    number: List[int]
    counter: int

def greeting_node(state:AgentState)->AgentState:
    state["name"] = f"Hi there, {state['name']}!"
    state["counter"] = 0
    return state

def random_node(state:AgentState)->AgentState:
    """this node generates a random number from 0 to 10"""
    state["number"].append(random.randint(0,10))
    state["counter"] +=1
    return state

def should_continue(state:AgentState)-> AgentState:
    """function deciding whether the loop should continue or not"""
    if state["counter"] < 5:
        print("loop number: ",state["number"])
        return "loop" #continue loop
    else:
        return "exit" #exit the loop
        
graph = StateGraph(AgentState)
graph.add_node("greet_node",greeting_node)
graph.add_node("random_node",random_node)

graph.set_entry_point("greet_node")
graph.add_edge("greet_node","random_node")
#graph.add_edge(random_node,END) .. skipping the explicitly mentioning the endpoint bcs itis being done in our router's logic


graph.add_conditional_edges(
    "random_node", #source node
    should_continue, #routing function/action 
    {
        #edge:node
        "loop":"random_node", #seld loop
        "exit":END
    }
)

app = graph.compile()
result=app.invoke({"name":"bob","number":[],"counter":0})
print(result)