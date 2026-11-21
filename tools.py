from agents.decorators import tool

@tool
def check_jira_issue(issue_id: str) -> str:
    """Check the status of a Jira issue."""

    # Simulated Jira database
    jira_data = {
        "KAN-101": "In Progress",
        "KAN-102": "Blocked",
        "KAN-103": "Done"
    }

    status = jira_data.get(issue_id)

    if status:
        return f"Issue {issue_id} status is {status}"

    return f"Issue {issue_id} was not found"

@tool
def create_support_ticket(issue_id: str, description: str) -> str:
    """Create a simulated IT support ticket."""

    return (
        f"Support ticket created successfully!\n"
        f"Related issue: {issue_id}\n"
        f"Description: {description}\n"
        f"Ticket ID: IT-5001"
    )