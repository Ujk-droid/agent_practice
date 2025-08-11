import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled
# from openai.types.chat import 
import rich

load_dotenv()
set_tracing_disabled(disabled=True)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

agent = Agent(
    name="agent",
    instructions="You are a helpful assistant.",
    model=OpenAIChatCompletionsModel(
        model="deepseek/deepseek-chat-v3-0324:free",
        openai_client=client
    )
)


async def main():
    result =  Runner.run_streamed(agent, "Write a story about a cat in 10 lines.")
    
    async for event in result.stream_events():
      
        if event.type == "raw_response_delta":
            delta = event.data.delta
            if delta:
                rich.print(f"[bold yellow]{delta}[/bold yellow]", end="", flush=True)


asyncio.run(main())
