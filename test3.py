import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.tools import AgentTool
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient


async def main() -> None:
    model= "llama3.2:1b"
    model_client = OllamaChatCompletionClient(
        model=model,
        host="http://localhost:11434",
    )

    funny_joke_agent = AssistantAgent(
        "funny_joke_expert",
        model_client=model_client,
        system_message="You are a funny joke expert.",
        description="A funny joke assistant.",
        model_client_stream=True,
    )
    funny_joke_agent_tool = AgentTool(funny_joke_agent, return_value_as_last_message=True)

    math_agent = AssistantAgent(
        "math_expert",
        model_client=model_client,
        system_message="You are a math expert.",
        description="A math expert assistant.",
        model_client_stream=True,
    )
    math_agent_tool = AgentTool(math_agent, return_value_as_last_message=True)

    chemistry_agent = AssistantAgent(
        "chemistry_expert",
        model_client=model_client,
        system_message="You are a chemistry expert.",
        description="A chemistry expert assistant.",
        model_client_stream=True,
    )
    chemistry_agent_tool = AgentTool(chemistry_agent, return_value_as_last_message=True)

    agent = AssistantAgent(
        "assistant",
        system_message="You are a general assistant. Use expert tools when needed.",
        model_client=model_client,
        model_client_stream=True,
        tools=[chemistry_agent_tool, math_agent_tool, funny_joke_agent_tool],
        max_tool_iterations=10,
    )
    await Console(agent.run_stream(task="What is the integral of x^2?"))
    await Console(agent.run_stream(task="What is the molecular weight of water?"))
    await Console(agent.run_stream(task="Tell me a funny joke?"))


asyncio.run(main())