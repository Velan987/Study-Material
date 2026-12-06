import os
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class ChatState(TypedDict):
    messages: Annotated[list, add_messages]

def chatbot(state: ChatState) -> ChatState:
    return {"messages": [llm.invoke(state["messages"])]}


from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

llm = init_chat_model("gpt-4.1-mini",
    model_provider="openai",
    api_key=os.environ["API_KEY"],
    base_url="https://llm-proxy.us-east-2.int.infra.intelligence.webex.com/openai/v1",
    temperature=0,)


state_graph = StateGraph(ChatState)
state_graph.add_node("chatbot_node", chatbot);

state_graph.add_edge(START, "chatbot_node")
state_graph.add_edge("chatbot_node", END)

graph = state_graph.compile()

message = {"role": "user", "content": "Who placed second footstep in moon"}
response = graph.invoke({"messages": [message]})

response["messages"]

state = None
while(True):
    in_message = input("You :")
    if in_message.lower() in {"quit", "exit"}:
        break
    if state is None:
        state : ChatState = {
            "messages": [{"role": "user", "content": in_message}]
        }
    else:
        state["messages"].append({"role": "user", "content": in_message})

    state = graph.invoke(state)
    print("Bot :", state["messages"][-1].content)