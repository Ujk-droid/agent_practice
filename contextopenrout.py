from dotenv import load_dotenv
from agents import Agent, OpenAIChatCompletionsModel ,Runner,RunContextWrapper ,enable_verbose_stdout_logging, function_tool, set_tracing_disabled
from openai import AsyncOpenAI
import os 
from pydantic import BaseModel
import rich

load_dotenv()
enable_verbose_stdout_logging()
set_tracing_disabled(disabled=True)

OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")

class User_Info(BaseModel):
    name:str
    age:int
    isalive:bool
    Roll_number:str

my_info=User_Info(name="muddassir",age=16, isalive=True ,Roll_number="ab123")

def dynamic_ins(wrapper:RunContextWrapper[User_Info] ,agent:Agent):
    wrapper.context.name="malahim"
    return f"user name is {wrapper.context.name} and age {wrapper.context.age} "
@function_tool
async def malahim_info(wrapper:RunContextWrapper[User_Info]):
    """this tool is about malahim's information"""
    return f" when ever user ask roll number you see given tool malahim_info roll number of the user{wrapper.context.Roll_number}"

client=AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

agent=Agent[User_Info](
    name="agent",
    instructions=dynamic_ins,
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-chat-v3-0324:free" ,openai_client=client),
    tools=[malahim_info],
)

result=Runner.run_sync(agent,"what is the name of user?and what is the age of user.please give answer in english" ,context=my_info)
rich.print(f"[bold yellow]{result.final_output}[/bold yellow]")

