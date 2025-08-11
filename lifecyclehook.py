import asyncio
from agents import Agent ,Runner, TracingProcessor ,enable_verbose_stdout_logging,add_trace_processor 
from dotenv import load_dotenv



load_dotenv()
enable_verbose_stdout_logging()
class MyTraceClass( TracingProcessor):
   def __init__(self):
      self.traces=[]
      self.spans=[]
      def on_trace_start(self,trace):

agent=Agent(
    name="life",
    instructions="you are a help full assistant.",
     model="gpt-4.1-mini",
)
async def main():
    async with ("uzma_trace"):

     result=  await Runner.run(agent,"what is your name?")
     result.final_output
    result=  await Runner.run(agent,"result.final_output")
    result.final_output
   
    asyncio.run(main())

