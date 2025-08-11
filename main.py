
from dotenv import load_dotenv
from agents import Agent, Runner, output_guardrail, RunContextWrapper, GuardrailFunctionOutput, enable_verbose_stdout_logging, OutputGuardrailTripwireTriggered, trace
import rich
from typing import Any


load_dotenv()
enable_verbose_stdout_logging()

agent=Agent(

    name="agent",
    instructions="you are help full assistant",
      model="gpt-4.1-mini",
)
result=Runner.run_sync(agent,"hi")
rich.print(result)