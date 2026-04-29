import requests
from requests.auth import HTTPBasicAuth
from config import AZURE_ORG, AZURE_PROJECT, AZURE_PAT, MOCK_API
from utils.decorators import log_call, retry


@log_call
@retry(times=3)
def create_azure_ticket(incident):

    incident_type = type(incident).__name__.replace("Incident", "").lower()

    if not incident_type:
        incident_type = "general"

    tags = f"{incident_type}; {incident.severity}"

    payload = [
        {
            "op": "add",
            "path": "/fields/System.Title",
            "value": incident.title
        },
        {
            "op": "add",
            "path": "/fields/System.Description",
            "value": incident.description
        },
        {
            "op": "add",
            "path": "/fields/System.Tags",
            "value": tags
        }
    ]

    if MOCK_API:
        print("Azure Payload:", payload)
        return f"MOCK-AZURE-{incident.id}"

    url = f"https://dev.azure.com/{AZURE_ORG}/{AZURE_PROJECT}/_apis/wit/workitems/$Task?api-version=7.0"

    response = requests.patch(
        url,
        auth=HTTPBasicAuth("", AZURE_PAT),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json-patch+json"
        },
        json=payload
    )

    print("Azure Status:", response.status_code)
    print("Azure Response:", response.text)

    response.raise_for_status()
    return str(response.json()["id"])