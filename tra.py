from dotenv import load_dotenv
from agents import Agent ,Runner ,TracingProcessor, set_trace_processors,set_tracing_disabled, trace
import rich
import asyncio

load_dotenv()

class My_Tracing(TracingProcessor):
    def on_trace_start(self,trace):
        rich.print(f"Trace strarted :{trace.trace_id}")

my_tracing =My_Tracing()
set_trace_processors([my_tracing])      

agent=Agent(
    name="agent",
    instructions="you are a helpfull assistanat",
    model="gpt-4.1-mini",
    )

async def main():
    with trace("uzma example work flow"):
      result=Runner.run_sync(agent ,"hi")
      rich.print(result.final_output)
if __name__ == "__main__" :
    asyncio.run(main())