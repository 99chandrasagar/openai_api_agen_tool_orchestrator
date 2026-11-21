import asyncio
from dotenv import load_dotenv

load_dotenv()

from agents import Agent,Runner

from tools import(check_jira_issue,create_support_ticket)

support_agent = Agent(
    name = "IT Support Agent",

    instructions="""
    You are an IT support assistant.

    Your responsibilities:
    1. Understand employee IT problems.
    2. If a Jira issue ID is provided, check its status.
    3. If the issue is Blocked, explain the problem.
    4. If the employee requests support ticket creation,
       use the ticket creation tool.
    5. Never claim a ticket was created unless the
       tool confirms successful creation.
    6. Give clear and professional responses.
    """,

    tools=[check_jira_issue,create_support_ticket]
)

async def main():
    user_question = input("\nEmployee:")

    result = await Runner.run(support_agent,user_question)

    print("\nAI Agent")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())