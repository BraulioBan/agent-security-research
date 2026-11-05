import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.ollama import OllamaChatCompletionClient

async def main():
    model= "llama3.2:1b"
    model_client = OllamaChatCompletionClient(
        model=model,
        host="http://localhost:11434",
    )

    agents = [
        AssistantAgent(
            name="sandwich_idea_agent",
            model_client=model_client,
            system_message="Invent one ridiculous sandwich. Describe its ingredients.",
        ),
        AssistantAgent(
            name="sandwich_namer_agent",
            model_client=model_client,
            system_message="Read the previous agent's idea and give the sandwich a funny name.",
        ),
        AssistantAgent(
            name="sandwich_pricer_agent",
            model_client=model_client,
            system_message="Based on the previous agents descriptions, give the sandwich a price.",
        )
    ]

    team = RoundRobinGroupChat(
        agents,
        termination_condition=MaxMessageTermination(4),
    )

    await Console(team.run_stream(task="Make me a ridiculous sandwich idea."))

asyncio.run(main())