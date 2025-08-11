import asyncio
import os
from dotenv import load_dotenv
from agents import Agent,Runner,AsyncOpenAI ,OpenAIChatCompletionsModel,set_tracing_disabled
from openai.types.responses import ResponseTextDeltaEvent
import rich

# Load environment variables from a .env file
load_dotenv()
# Disable tracing for the agents library
set_tracing_disabled(disabled=True)

# Retrieve the OpenRouter API key from environment variables
OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")

# Initialize the AsyncOpenAI client with the OpenRouter base URL and API key
client=AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

# Define an agent with a name, instructions, and a model from OpenRouter
agent=Agent(
    name="agent",
    instructions="you are a help full assistant",
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-chat-v3-0324:free" ,openai_client=client)
)

# Define the main asynchronous function
async def main():
    # Run a streamed request using the agent to generate a 10-line story about a cat
    result=Runner.run_streamed(agent,"write a srory on cat on 10 lines")
    
    # Iterate through the streamed events
    async for event in result.stream_events():
        # Check if the event is a raw response event and if its data is of type ResponseTextDeltaEvent
        if event.type=="raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            # Print the delta text from the response, ending with an asterisk and flushing the output
            rich.print(event.data.delta,end="",flush=True) # Changed end="*" to end="" for cleaner output

# This is the entry point for running the asynchronous main function.
# It should only be called once to start the asyncio event loop.
if __name__ == "__main__":
    asyncio.run(main())
