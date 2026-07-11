from abc import ABC
from enum import StrEnum

from openai import OpenAI

from config.environment import EnvironmentVariables


env_vars = EnvironmentVariables()


class AgentType(StrEnum):
    OPENAI_AGENT = "OPENAI_AGENT"


class Agent(ABC):
    def answer(self, question: str) -> str:
        raise Exception("Method not implemented yet")

    def execute_tool(self, question: str) -> None:
        raise Exception("Method not implemented yet")


class OpenAIAgent(Agent):
    agent_type: AgentType

    def __init__(self):
        self._client = OpenAI()

    def answer(self, question: str) -> str:
        completion = self._client.chat.completions.create(
            model=env_vars.OPENAI_MODEL,
            messages=[{"role": "user", "content": question}],
        )

        if not completion or not completion.choices[0].message.content:
            raise Exception("What the actual fuck, even OpenAI fails now")

        return completion.choices[0].message.content

    def execute_tool(self, question: str) -> None: ...
