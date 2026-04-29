import json
from models.incident import create_incident_object
from services.servicenow import create_servicenow_ticket
from services.jira import create_jira_ticket
from services.azure_boards import create_azure_ticket
from models.report import ReportGenerator


def main():
    # Read JSON
    with open("data/incidents.json", "r") as f:
        data = json.load(f)

    incidents = []

    # Create objects + classify
    for item in data:
        inc = create_incident_object(item)
        inc.classify()
        incidents.append(inc)

    # Create tickets
    for inc in incidents:
        inc.ticket_ids["snow"] = create_servicenow_ticket(inc)
        inc.ticket_ids["jira"] = create_jira_ticket(inc)
        inc.ticket_ids["azure"] = create_azure_ticket(inc)

    # Generate report
    report = ReportGenerator(incidents)
    report.generate_html()


if __name__ == "__main__":
    main()


    