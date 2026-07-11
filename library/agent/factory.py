from library.agent.agent import Agent, AgentType, OpenAIAgent


class AgentFactory:
    @staticmethod
    def make(agent_type: AgentType) -> Agent:
        agent = None

        match agent_type:
            case AgentType.OPENAI_AGENT:
                agent = OpenAIAgent()
            case _:
                agent = OpenAIAgent()

        return agent
