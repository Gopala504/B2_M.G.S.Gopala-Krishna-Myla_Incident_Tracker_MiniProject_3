from datetime import datetime
from utils.classifier import detect_type, detect_severity


class Incident:
    def __init__(self, id, title, description, reported_by, timestamp, assigned_team):
        self.id = id
        self.title = title
        self.description = description
        self.reported_by = reported_by
        self.timestamp = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        self.assigned_team = assigned_team
        self._severity = None
        self.ticket_ids = {}

    def classify(self):
        raise NotImplementedError("Subclasses must implement classify()")

    @property
    def severity(self):
        return self._severity

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "reported_by": self.reported_by,
            "timestamp": self.timestamp.isoformat(),
            "assigned_team": self.assigned_team,
            "severity": self.severity,
            "ticket_ids": self.ticket_ids
        }

    def __str__(self):
        return f"{self.id} - {self.title} - {self.severity}"

    def __repr__(self):
        return f"Incident(id={self.id}, severity={self.severity})"

    def __lt__(self, other):
        order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        return order[self.severity] < order[other.severity]


class NetworkIncident(Incident):
    def __init__(self, *args):
        super().__init__(*args)
        self.affected_host = "Unknown"
        self.protocol = "TCP"

    def classify(self):
        text = self.title + " " + self.description
        self._severity = detect_severity(text)
        return self._severity

    def escalate(self):
        return "Network team alerted"


class AppIncident(Incident):
    def __init__(self, *args):
        super().__init__(*args)
        self.app_name = "Unknown App"
        self.error_code = "N/A"

    def classify(self):
        text = self.title + " " + self.description
        self._severity = detect_severity(text)
        return self._severity

    def get_stack_trace(self):
        return "Sample stack trace logs"


class SecurityIncident(Incident):
    def __init__(self, *args):
        super().__init__(*args)
        self.threat_type = "Unknown Threat"
        self.source_ip = "0.0.0.0"

    def classify(self):
        text = self.title + " " + self.description
        self._severity = detect_severity(text)
        return self._severity

    def notify_soc(self):
        return "SOC team notified"


class IncidentIterator:
    def __init__(self, incidents, severity_filter=None):
        self.incidents = incidents
        self.severity_filter = severity_filter
        self.index = 0

        if severity_filter:
            self.incidents = [i for i in incidents if i.severity == severity_filter]

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.incidents):
            raise StopIteration
        incident = self.incidents[self.index]
        self.index += 1
        return incident


def batch_incidents(incidents, batch_size=3):
    for i in range(0, len(incidents), batch_size):
        yield incidents[i:i + batch_size]


def create_incident_object(data):
    text = data["title"] + " " + data["description"]
    incident_type = detect_type(text)

    common_args = (
        data["id"],
        data["title"],
        data["description"],
        data["reported_by"],
        data["timestamp"],
        data["assigned_team"]
    )

    if incident_type == "network":
        return NetworkIncident(*common_args)
    elif incident_type == "security":
        return SecurityIncident(*common_args)
    elif incident_type == "app":
        return AppIncident(*common_args)
    else:
        return AppIncident(*common_args)