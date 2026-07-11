from library.agent.agent import AgentType
from library.agent.factory import AgentFactory


def cli_main():
    agent = AgentFactory.make(AgentType.OPENAI_AGENT)

    print(
        "Welcome to the CLI agent tester, here you will be able to do one of the greatest things (jk)"
    )
    print("press q to quit")
    while True:
        question = input("\nask the agent: ")

        if question in ("quit", "q", "exit", "e"):
            break

        answer = agent.answer(question)
        print(f"Agent: {answer}")

    ...


if __name__ == "__main__":
    cli_main()
