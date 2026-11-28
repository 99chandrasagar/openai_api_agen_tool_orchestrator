
def check_jira_issue(issue_id: str) -> str:
    """
    Check the status of a Jira issue.
    """

    jira_data = {
        "KAN-101": "In Progress",
        "KAN-102": "Blocked",
        "KAN-103": "Done"
    }

    status = jira_data.get(issue_id)

    if status:
        return f"Issue {issue_id} status is {status}"

    return f"Issue {issue_id} was not found"


def create_support_ticket(
    issue_id: str,
    description: str
) -> str:
    """
    Simulate creating an IT support ticket.
    """

    return (
        "Support ticket created successfully!\n"
        "Ticket ID: IT-5001\n"
        f"Related issue: {issue_id}\n"
        f"Description: {description}"
    )
