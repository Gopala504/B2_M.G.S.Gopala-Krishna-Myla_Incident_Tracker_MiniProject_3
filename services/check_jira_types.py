import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import requests
from requests.auth import HTTPBasicAuth
from config import JIRA_DOMAIN, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY

url = f"https://{JIRA_DOMAIN}/rest/api/3/issue/createmeta/{JIRA_PROJECT_KEY}/issuetypes"

response = requests.get(
    url,
    auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_API_TOKEN),
    headers={"Accept": "application/json"}
)

print("Status:", response.status_code)
print(response.text)