import re
from urllib.parse import urlparse

def analyze_indicator(indicator):

    indicator = indicator.strip()

    if not indicator:
        return {
            "type": "Unknown",
            "severity": "Unknown",
            "description": "Empty input"
        }

    # Email detection
    if re.match(r"^[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}$", indicator):
        return {
            "type": "Email",
            "severity": "Informational",
            "description": "Email address identified. This does not establish that it is compromised."
        }

    # IP address detection
    ip_pattern = r"^(?:\d{1,3}\.){3}\d{1,3}$"

    if re.match(ip_pattern, indicator):
        parts = indicator.split(".")

        if all(0 <= int(part) <= 255 for part in parts):
            return {
                "type": "IP Address",
                "severity": "Unknown",
                "description": "IP address format detected. Reputation needs external verification."
            }

    # URL detection
    parsed = urlparse(indicator)

    if parsed.scheme in ["http", "https"] and parsed.hostname:
        return {
            "type": "URL",
            "severity": "Unknown",
            "description": "URL identified. No malicious activity has been confirmed."
        }

    # Domain detection
    if re.match(r"^(?=.{1,253}$)(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$", indicator):
        return {
            "type": "Domain",
            "severity": "Unknown",
            "description": "Domain identified. Reputation needs verification."
        }

    return {
        "type": "Unknown",
        "severity": "Unknown",
        "description": "Could not identify the indicator format."
    }