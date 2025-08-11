from attr import dataclass
from dotenv import load_dotenv
from agents import Agent, RunContextWrapper, Runner, function_tool 
import rich

load_dotenv()

@dataclass
class User_Info:
    name: str
    uid: int
    age:int

User_Information = User_Info(name="uzma", uid=7 , age=25)

@function_tool
def get_user_age(ctx :RunContextWrapper[User_Info]):
    return f"user age is {ctx.context.age}"

def dynamic_instruction(ctx: RunContextWrapper[User_Info], agent=Agent) -> str:
    return f" when user ask for age  you use get_user_age {ctx.context.name} {ctx.context.uid}"
   

agent = Agent[User_Info](
    name="agent",
    instructions=dynamic_instruction,  
    model="gpt-4.1-mini",
    tools=[get_user_age],
)

result = Runner.run_sync(agent, "What is the age and name of the user?", context=User_Information)

rich.print(result.final_output)
