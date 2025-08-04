#ReAct = Reasoning and Action
#objectives:
# 1. how to create tools
# 2. working with ToolMessages


from typing import Annotated,Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, ToolMessage, SystemMessage, HumanMessage
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

load_dotenv()
#BaseMessage - it serves as the abstract base class for all types of msgs used in the converstaion with chat models
#ToolMessage - for passing the result of executing a tool back to a model

#annotated just tells the infromation (meetadata) about the reference
#sequence automatically handles the state updates for sequences such as by adding new messages to chat history

#add_message is a Reducer function - takes the current state, a new piece of data, and returns a new, updated state
#without reducer, updates would have replaced the existing values enitrely 

#it basically appends instead of overwriting


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages] #this agent state has a key messages, which is a list(sequence) of BaseMessages. and annotated adds the metadata, specifying add_message helps in merging the new state in the current state


#defining decorator 
@tool 
def add(a:int, b:int):
    """this is an addition function that adds 2 numbers """
    return a+b
@tool
def subtract(a:int, b:int):
    """this is an subtract function that adds 2 numbers """
    return a-b
@tool
def multiply(a:int, b:int):
    """this is an multiply function that adds 2 numbers """
    return a*b
tools = [add, subtract, multiply] #creating a list 

model= ChatGroq(model="Llama3-70b-8192").bind_tools(tools) #giving our LLM the access to our tools by binding it 

def model_call(state:AgentState)-> AgentState:
    system_prompt=SystemMessage(
        content= "You are my AI assistant, please answer my query to the best of your ability."
                                )
    response = model.invoke([system_prompt] + state["messages"]) #system message
    return {"messages":[response]}

def should_continue(state:AgentState)-> AgentState:
    messages=state["messages"]
    last_message = messages[-1]
    if not last_message.tool_calls:
        return "end"
    else:
        return "continue" #if there is tool calling, we'll continue
    
graph = StateGraph(AgentState)

graph.add_node("our_agent",model_call)

#creating tool node
tool_node= ToolNode(tools=tools)
graph.add_node("tools",tool_node)

graph.set_entry_point("our_agent")

graph.add_conditional_edges(
    "our_agent",
    should_continue,
    {
        "continue":"tools",
        "end":END,
    }
)

graph.add_edge("tools","our_agent")

app=graph.compile()

def print_stream(stream):
    for s in stream: #for each state
        message = s["messages"][-1]
        if isinstance(message,tuple):
            print(message) #print the tuple
        else:
            message.pretty_print()
        

inputs = {"messages": [HumanMessage(content="add 1 + 1 and then multiply by 7")]}

print_stream(app.stream(inputs,stream_mode="values"))
