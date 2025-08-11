from typing import Any
from dotenv import load_dotenv
import rich
from agents import Agent, RunContextWrapper, RunHooks, Runner, enable_verbose_stdout_logging, function_tool

load_dotenv()
enable_verbose_stdout_logging()

class MyRunnerHook(RunHooks):
    async def on_agent_start(self, context: RunContextWrapper, agent: Agent) -> None:
        rich.print(f"my agent is start here.....")

    async def on_agent_end(self, context: RunContextWrapper, agent: Agent, output: Any) -> None:
        rich.print(f"[red]my agent is end here.....")

    async def on_hands_off(self, context: RunContextWrapper, agent: Agent, to_agent: Agent) -> None:
        rich.print(f" [red]my agent is handsoff.....")

    async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool) -> None:
        rich.print(f" [green]my tool is start here.....")

    async def on_tool_end(self, context: RunContextWrapper, agent: Agent, tool, result: str) -> None:
        rich.print(f" [yellow]my tool is end here.....[/yellow]")

my_runner_hook = MyRunnerHook()

@function_tool
def time_tool():
    return "current time is 6:pm"

# ✅ Use a valid model here
sec_agent = Agent(
    name="sec_agent",
    instructions="you are helpfull assistant",
    model="gpt-4.1-mini",
)

agent = Agent(
    name="triage_agent",
    instructions="you are helpfull assistant",
    model="gpt-4.1-mini",
    handoffs=[sec_agent],
    tools=[time_tool]
)

result = Runner.run_sync(agent, "call time tool,call sec_agent", hooks=my_runner_hook)
rich.print(result.final_output)