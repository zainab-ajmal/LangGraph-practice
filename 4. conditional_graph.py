#designing multiple nodes to perform different operations
#creating router node to handle decision-making and control graph flow

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

#creating state scehma
class AgentState(TypedDict):
    number1 : int
    number2 : int
    answer: int
    operation : str

def adder (state:AgentState)-> AgentState:
    state["answer"] = state["number1"] + state["number2"]
    return state

def subtractor(state:AgentState)->AgentState:
    state["answer"] = state["number1"] - state["number2"]
    return state

def decide_next_node(state:AgentState)->AgentState:
    """This node will select the next node of the graph"""

    if state["operation"] == "+":
        return "addition_operation" #we are returning an edge here
    elif state["operation"] == "-":
        return "subtraction_operation"
    
graph = StateGraph(AgentState)
graph.add_node("add_node",adder)
graph.add_node("subtract_node",subtractor)

#there is a subtle diff bw the adder and subtractor nodes and the decide node, i.e. 
#in the former ones we are returning updated states, however in the decide next node we
#are returning an edge. therefore, the adding node method we have used previously would
#not work for this. so we'll use it as follow:

graph.add_node("router", lambda state:state) #the input state will be the output state (think of it as a passthrough function.. bcs in our decision function, we are just making comparisons and not assigning any values)

#we are setting router as our start poit bcs it will make decision of whether to call the add or sub node next
graph.add_edge(START,"router") #this is another way of setting the entry point
graph.add_conditional_edges(
    "router", #source
    decide_next_node,
    {   #path
        #edge:node
        "addition_operation":"add_node", #path map
        "subtraction_operation" : "subtract_node"
    }
)

graph.add_edge("add_node",END)
graph.add_edge("subtract_node",END)
app =  graph.compile()

#result=app.invoke({"number1":10, "number2": 20,"operation":"+"})
#print(result["answer"])

#another method is:

initial_state_1= AgentState(number1=10, operation="-", number2=5)
result = app.invoke(initial_state_1)
print(result["answer"])
