import requests
from requests.auth import HTTPBasicAuth
from config import SERVICENOW_URL, SERVICENOW_USERNAME, SERVICENOW_PASSWORD, MOCK_API
from utils.decorators import log_call, retry


@log_call
@retry(times=3)
def create_servicenow_ticket(incident):
    payload = {
        "short_description": incident.title,
        "description": incident.description,
        "urgency": "1" if incident.severity == "critical" else "2" if incident.severity == "high" else "3",
        "impact": "1" if incident.severity == "critical" else "2" if incident.severity == "high" else "3",
        "category": "software",

        # This is System Administrator user sys_id
        # Adding this makes incidents visible in your current Caller = System Administrator filter
        "caller_id": "6816f79cc0a8016401c5a33be04be441"
    }

    if MOCK_API:
        print("ServiceNow Payload:", payload)
        return f"MOCK-SNOW-{incident.id}"

    url = f"{SERVICENOW_URL}/api/now/table/incident"

    response = requests.post(
        url,
        auth=HTTPBasicAuth(SERVICENOW_USERNAME, SERVICENOW_PASSWORD),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json"
        },
        json=payload
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    response.raise_for_status()
    data = response.json()

    return data["result"]["number"]