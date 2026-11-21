
import asyncio
from dotenv import load_dotenv

load_dotenv()

from agents import Agent, Runner

from tools import (
    check_jira_issue,
    create_support_ticket
)

jira_agent = Agent(
    name="Jira Specialist",
    handoff_description="Handles Jira issue status checks.",
    instructions="""
    You are a Jira specialist.
    Check Jira issues using the available tool.
    Explain the issue status.
    """,
    tools=[check_jira_issue]
)

support_agent = Agent(
    name="IT Support Specialist",
    handoff_description="Handles IT support and ticket requests.",
    instructions="""
    You are an IT support specialist.
    Create simulated support tickets when requested.
    Use the available ticket creation tool.
    """,
    tools=[create_support_ticket]
)

manager_agent = Agent(
    name="IT Manager",
    instructions="""
    You are the main IT manager agent.

    Route Jira-related status questions
    to the Jira specialist.

    Route ticket creation requests
    to the IT Support specialist.

    Give the employee a clear final response.
    """,
    handoffs=[
        jira_agent,
        support_agent
    ]
)

async def main():

    question = input("Employee: ")

    result = await Runner.run(
        manager_agent,
        question
    )

    print("\nFinal response:")
    print(result.final_output)

    print("\nHandled by:")
    print(result.last_agent.name)

if __name__ == "__main__":
    asyncio.run(main())