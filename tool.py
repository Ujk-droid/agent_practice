from agents import Agent, Runner, function_tool, ModelSettings ,enable_verbose_stdout_logging
from agents.agent import StopAtTools
import rich
from dotenv import load_dotenv

load_dotenv()
enable_verbose_stdout_logging()

@function_tool
def get_weather(city: str) -> str:
    return f"The weather in {city} is sunny."


@function_tool
def get_support_details(city: str) -> str:
    return f"The support detail of {city} is.123456789"


agent = Agent(
    name="haiku_agent",
    model="gpt-4.1-mini",
    instructions="always respond in haiku form",
    tools=[get_weather, get_support_details],
    tool_use_behavior=StopAtTools(stop_at_tool_names=[get_support_details])  # ✅ FIXED: list brackets []
)

result = Runner.run_sync(agent, "what is the weather of karachi also support details")
rich.print(result.final_output)
