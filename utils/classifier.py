import re

# Regex patterns
NETWORK_PATTERN = re.compile(r"(tcp|udp|icmp|vlan|switch|network|dns|packet)", re.IGNORECASE)
SECURITY_PATTERN = re.compile(r"(breach|ransomware|phishing|malware|unauthorized|login)", re.IGNORECASE)
APP_PATTERN = re.compile(r"(error|exception|http|api|timeout|nullpointer)", re.IGNORECASE)

CRITICAL_PATTERN = re.compile(r"(down|outage|breach|ransomware|production)", re.IGNORECASE)
HIGH_PATTERN = re.compile(r"(timeout|failing|unavailable|unreachable)", re.IGNORECASE)
MEDIUM_PATTERN = re.compile(r"(slow|degraded|warning|intermittent)", re.IGNORECASE)


def detect_type(text: str) -> str:
    if re.search(SECURITY_PATTERN, text):
        return "security"
    elif re.search(NETWORK_PATTERN, text):
        return "network"
    elif re.search(APP_PATTERN, text):
        return "app"
    else:
        return "general"


def detect_severity(text: str) -> str:
    if re.search(CRITICAL_PATTERN, text):
        return "critical"
    elif re.search(HIGH_PATTERN, text):
        return "high"
    elif re.search(MEDIUM_PATTERN, text):
        return "medium"
    else:
        return "low"