from agents import Agent
from my_confg.gemini_confg import MODEL
from my_tool.tools import get_weather



weather_agent = Agent(
    name = "weather assistant",
    instructions = """You are a weather assistant.
    If a user asks about the weather, use the get_weather tool.""",
    model = MODEL,
    tools = [get_weather]
)
