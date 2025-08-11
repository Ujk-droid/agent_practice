from dotenv import load_dotenv
from agents import Agent, Runner, enable_verbose_stdout_logging
from agents.events import EventType
import asyncio
import rich

load_dotenv()
enable_verbose_stdout_logging()

agent = Agent(
    name="agent",
    instructions="You are a helpful assistant.",
    model="gpt-4.1-mini",
)

# Directly run the event loop without defining `async def main()`
async def stream_response():
    async for event in Runner.run_streamed(agent, "hi"):
        if event.event_type == EventType.DELTA:
            delta_text = event.delta.text
            if delta_text:
                rich.print(f"[bold cyan]{delta_text}[/bold cyan]", end="")

# Run the async function without wrapping in a `main()` function
asyncio.run(stream_response())
