import os
import requests
import base64
from pathlib import Path
from dotenv import load_dotenv

# Project folder path
BASE_DIR = Path(__file__).resolve().parent

# Load API key from .env
load_dotenv(BASE_DIR / ".env")

# Define API_KEY
API_KEY = os.getenv("VIRUSTOTAL_API_KEY")

BASE_URL = "https://www.virustotal.com/api/v3"


def check_indicator(indicator, indicator_type):

    if not API_KEY:
        return {"error": "VirusTotal API key not configured"}

    allowed_types = {
        "IP Address": "ip_addresses",
        "Domain": "domains",
        "URL": "urls"
    }

    if indicator_type not in allowed_types:
        return {"error": "Unsupported indicator type"}

    endpoint = allowed_types[indicator_type]

    if indicator_type == "URL":
        indicator = base64.urlsafe_b64encode(
            indicator.encode()
        ).decode().rstrip("=")

    url = f"{BASE_URL}/{endpoint}/{indicator}"

    headers = {
        "x-apikey": API_KEY
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        if response.status_code == 404:
            return {"status": "Not found in VirusTotal"}

        response.raise_for_status()

        data = response.json()

        stats = data["data"]["attributes"].get(
            "last_analysis_stats", {}
        )

        return {
            "status": "Analysis retrieved",
            "malicious": stats.get("malicious", 0),
            "suspicious": stats.get("suspicious", 0),
            "harmless": stats.get("harmless", 0),
            "undetected": stats.get("undetected", 0)
        }

    except requests.RequestException as error:
        return {"error": f"VirusTotal request failed: {error}"}

    except (KeyError, ValueError):
        return {"error": "Unexpected API response"}