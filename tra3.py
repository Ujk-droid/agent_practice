import abc
import asyncio
import os
from typing import Any
from agents import Agent, Runner, Span, Trace, TracingProcessor, enable_verbose_stdout_logging, set_default_openai_api, set_trace_processors, trace
from dotenv import load_dotenv
import rich

load_dotenv()
enable_verbose_stdout_logging()  


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable not set.")
    

class Ltrace(TracingProcessor):
    def __init__(self):  
        self.traces = []
        self.spans = []

    def on_trace_start(self, trace) -> None:
        """Called when a trace is started."""
        self.traces.append(trace)
        print(f"Trace started: {trace.trace_id}")

    def on_trace_end(self, trace) -> None:
        """Called when a trace is finished."""
        print(f"Trace ended: {trace.export()}")

    def on_span_start(self, span) -> None:
        """Called when a span is started."""
        self.spans.append(span)
        print(f"Span started: {span.span_id}")
        print(f"Span details: ")
        print(span.export())

    def on_span_end(self, span) -> None:
        """Called when a span is finished. Should not block or raise exceptions."""
        print(f"Span ended: {span.span_id}")
        print(f"Span details:")
        print(span.export())

    def force_flush(self) -> None:
        """Forces an immediate flush of all queued spans/traces."""
        print("Forcing flush of trace data")

    def shutdown(self) -> None:
        """Called when the application stops."""
        print("=======Shutting down trace processor========")
     
        print("Collected Traces:")
        for trace in self.traces:
            print(trace.export())
        print("Collected Spans:")
        for span in self.spans:
            print(span.export())


local = Ltrace()
set_trace_processors([local])
set_default_openai_api("chat_completions")
#

agent = Agent(
    name="triage agent",
    instructions="You are a helpful assistent.",
    model="gpt-4.1-mini",
)

async def main():
    with trace("uzma workfloe"):
        first_result = await Runner.run(agent, "Start the task")
        second_result = await Runner.run(agent, f"Rate this result: {first_result.final_output}")
        rich.print(f"Result: {first_result.final_output}")
        rich.print(f"Rating: {second_result.final_output}")


asyncio.run(main())