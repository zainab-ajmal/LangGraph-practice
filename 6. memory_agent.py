#objective - create some sort of memory for our agent
import os
from dotenv import load_dotenv
from typing import TypedDict, List, Union
from langchain_core.messages import HumanMessage, AIMessage
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph,START,END

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

model = ChatGroq(model="Llama3-70b-8192", api_key=groq_api_key)

class AgentState(TypedDict):
    messages: List[Union[HumanMessage,AIMessage]]

model= ChatGroq(model="Llama3-70b-8192")

def process(state:AgentState)-> AgentState:
    """You are an AI agent that will solve all the queries in a friendly manner"""
    response = model.invoke(state["messages"])
    state["messages"].append(AIMessage(content=response.content)) #the response's content is being converted to an AI message which is being appended in the state

    print(f"\nAI:{response.content}")
    return state

graph=StateGraph(AgentState)
graph.add_node("process",process)
graph.add_edge(START,"process")
graph.add_edge("process",END)
agent = graph.compile()

conversation_history=[] #for maintaining the msg history

user_input=input("Enter: ")
while user_input!="exit":
    conversation_history.append(HumanMessage(content=user_input))
    result=agent.invoke({"messages":conversation_history}) #the entire conversation hisoty is being sent       
    #print(result["messages"])
    conversation_history=result["messages"] #updating the history
    user_input = input("Enter: ")
