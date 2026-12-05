from langchain_nimble import NimbleSearchTool
from langchain.tools import tool
import os
import requests



search_tool=NimbleSearchTool(
    k=1,#serach result
    deep_search= True, #deep search
    parsing_type="markdown"
)



@tool
def google_search(query:str):
    """
    use this tool to search real-time information and past information on google for user's query information
    Args:
        query - user search query for google search
    
    Return - result from google search
    """
    res=search_tool.invoke(query)
    return res






@tool
def weather_tool(city:str):
    """
    Get real time weather information like Temperature, Humidity and others

    Args:
        city - to search the weather of this city

    Return -  weather information from the API response
    """

    API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv("WEATHER_API_KEY")}"
    res= requests.get(API_URL)
    if res.status_code==200:
        return res.json()
    
    return "unable to find detils city: {city}"

ALL_TOOLS=[google_search,weather_tool]