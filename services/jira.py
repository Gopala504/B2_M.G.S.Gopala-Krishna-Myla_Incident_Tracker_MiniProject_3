import requests
from requests.auth import HTTPBasicAuth
from config import JIRA_DOMAIN, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY, MOCK_API
from utils.decorators import log_call, retry


@log_call
@retry(times=3)
def create_jira_ticket(incident):
    payload = {
        "fields": {
            "project": {
                "key": JIRA_PROJECT_KEY
            },
            "summary": incident.title,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": incident.description
                            }
                        ]
                    }
                ]
            },
         "issuetype": {
    "name": "Submit a request or incident"
},
            "labels": [
                "auto-triage",
                incident.severity
            ]
        }
    }

    if MOCK_API:
        print("Jira Payload:", payload)
        return f"MOCK-JIRA-{incident.id}"

    url = f"https://{JIRA_DOMAIN}/rest/api/3/issue"

    response = requests.post(
        url,
        auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_API_TOKEN),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json"
        },
        json=payload
    )

    print("Jira Status:", response.status_code)
    print("Jira Response:", response.text)

    response.raise_for_status()
    data = response.json()

    return data["key"]