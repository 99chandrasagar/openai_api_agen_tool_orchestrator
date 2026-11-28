from dotenv import load_dotenv
from google import genai
from google.genai import types


from gemini_tools import check_jira_issue, create_support_ticket

load_dotenv()

#initialize gemini client
client = genai.Client()

# Agent instructions
SYSTEM_INSTRUCTION = """
You are an IT Support AI Assistant.

Your responsibilities:

1. Understand employee IT requests.
2. Check Jira issue status when requested.
3. Use check_jira_issue to check an issue.
4. Create a support ticket only when explicitly requested.
5. Use create_support_ticket for ticket creation.
6. Never claim a tool succeeded unless it
   actually returned a successful result.
7. Give clear and professional responses.
"""

# Main application
def main():

    print("================================")
    print("     GEMINI IT SUPPORT AGENT")
    print("================================")

    user_question = input("\nEmployee: ")

    response = client.models.generate_content(

        model="gemini-3.8-flash",

        contents=user_question,

        config=types.GenerateContentConfig(

            system_instruction=SYSTEM_INSTRUCTION,

            tools=[
                check_jira_issue,
                create_support_ticket
            ]
        )
    )

    print("\nGemini AI Agent:")
    print(response.text)


if __name__ == "__main__":
    main()
