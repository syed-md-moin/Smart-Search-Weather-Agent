from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from tools import ALL_TOOLS
from langgraph.checkpoint.memory import InMemorySaver

def get_agent():
    """Get Agent with google search and weather search abilities"""
    return create_agent(
        
        system_prompt=(
            "You are only allowed to use the provided tools\n"
            "You are a assistant. that help answer user's query \n"
            "Use 'google_search' for web searches and to find real-time information about user's query.\n"
            "Use 'weather_tool' for weather details of the city."
   
        ),
        model=init_chat_model("groq:qwen/qwen3.8-27b"),
        tools=ALL_TOOLS,
        checkpointer=InMemorySaver()
    )  