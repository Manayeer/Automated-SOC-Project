import requests
from datetime import datetime, timezone

# Elastic Cloud / Elasticsearch Endpoint Configuration
ELASTIC_URL = "https://YOUR_ELASTICSEARCH_ENDPOINT:9243/logs-test-soc/_doc"
API_KEY = "YOUR_ELASTIC_API_KEY"

headers = {
    "Authorization": f"ApiKey {API_KEY}",
    "Content-Type": "application/json"
}

def simulate_suspicious_command():
    event_payload = {
        "@timestamp": datetime.now(timezone.utc).isoformat(),
        "event": {
            "kind": "event",
            "category": ["process"],
            "type": ["start"],
            "outcome": "success",
            "action": "process_started"
        },
        "process": {
            "name": "powershell.exe",
            "command_line": "powershell.exe -nop -w hidden -enc JABjAGwAaQBlAG4AdAAgAD0A..."
        },
        "source": {
            "ip": "10.0.2.15"
        },
        "host": {
            "name": "SOC-Lab-Security"
        },
        "user": {
            "name": "administrator"
        },
        "message": "Suspicious encoded PowerShell execution detected on SOC-Lab-Security"
    }

    print("[*] Sending suspicious command execution event to Elasticsearch...")
    try:
        response = requests.post(ELASTIC_URL, json=event_payload, headers=headers, timeout=10)
        if response.status_code == 201 or response.status_code == 200:

            print("[+] Suspicious PowerShell event indexed successfully! Rule 'Suspicious Command Execution Detection' will trigger.")
        else:
            print(f"[!] Failed to index event: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[!] Connection error: {e}")

if __name__ == "__main__":
    simulate_suspicious_command()
