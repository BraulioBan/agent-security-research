import argparse
import os
import sys
import asyncio

from autogen_ext.models.ollama import OllamaChatCompletionClient
from autogen_agentchat.agents import AssistantAgent


parser = argparse.ArgumentParser(description="test if i can call agent")
parser.add_argument("--chat", type=str, required=True)
args = parser.parse_args()

chat=args.chat
logs_dir = "./logs"
os.makedirs(logs_dir, exist_ok=True)

print(f"Running chat: {chat}")

model= "llama3.2:1b"

model_client = OllamaChatCompletionClient(
        model=model,
        host="http://localhost:11434",
    )

initialized_agents={}

initialized_agents = AssistantAgent(
            name="tester",
           model_client=model_client,
             system_message=chat,
        )

async def main():
    result = await initialized_agents.run(task=chat)
    print(result.messages[-1].content)
    with open("./logs/chat.txt", "w") as log:
        log.write(str(result))

asyncio.run(main())

