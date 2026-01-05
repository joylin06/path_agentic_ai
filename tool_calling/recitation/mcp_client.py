from workflows import Context, Workflow, step
from workflows.events import (
    StartEvent,
    StopEvent,
    InputRequiredEvent,
    HumanResponseEvent,
    Event,
)
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI
from llama_index.core.agent.workflow import (
    AgentStream,
)

import logging
import os
from dotenv import load_dotenv
load_dotenv()


logger = logging.getLogger(__name__)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)

class LoopEvent(Event):
    pass

# Agent worker flow 
class AgentWorkflow(Workflow):
    def __init__(self, tools) -> None:
        super().__init__(timeout=None)
        self.agent = FunctionAgent(
            tools=tools,
            llm=OpenAI(model="gpt-5-mini"),
            system_prompt="You are a helpful assistant.",
        )

    @step
    async def prepare(self, ctx: Context, ev: StartEvent) -> LoopEvent:
        return LoopEvent()

    @step
    async def human_step(
        self, ctx: Context, ev: HumanResponseEvent
    ) -> LoopEvent | StopEvent:
        prompt = ev.response
        if prompt in {"exit", "quit", "q"}:
            return StopEvent(result="user has quit")

        print()
        async for event in self.agent.run(prompt).stream_events():
            if isinstance(event, AgentStream):
                print(f"\033[;90;3m{event.delta}", end="\033[0m", flush=True)
        print()
        print()
        return LoopEvent()

    @step
    async def loop_step(
        self, ctx: Context, ev: LoopEvent
    ) -> InputRequiredEvent | StopEvent:
        return InputRequiredEvent(timeout=None, prefix="prompt: ")


# Combining with MCP

async def main() -> None:
    
    mcp_client = BasicMCPClient("python", args=["mcp_server.py"]) # local mcp server

    # using github mcp server (comment above mcp_client line and uncomment below)
    # mcp_client = BasicMCPClient(
    #     "https://api.githubcopilot.com/mcp/",
    #     headers={
    #         "Authorization": f"Bearer {os.getenv('GITHUB_PAT')}"
    #         # from https://github.com/github/github-mcp-server
    #     },
    # )
    
    mcp_tools = await McpToolSpec(client=mcp_client).to_tool_list_async()
    workflow = AgentWorkflow(mcp_tools)
    handler = workflow.run()

    async for event in handler.stream_events():
        if isinstance(event, InputRequiredEvent):
            # here, we can handle human input however you want
            # this means using input(), websockets, accessing async state, etc.
            # here, we just use input()
            response = input(event.prefix)
            handler.ctx.send_event(HumanResponseEvent(response=response))

    final_result = await handler
    logger.info(f"{final_result=}")


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
