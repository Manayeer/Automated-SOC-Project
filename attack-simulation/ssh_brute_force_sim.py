import requests
from datetime import datetime, timezone
import time

# Elastic Cloud / Elasticsearch Endpoint Configuration
ELASTIC_URL = "https://YOUR_ELASTICSEARCH_ENDPOINT:9243/logs-test-soc/_doc"
API_KEY = "YOUR_ELASTIC_API_KEY"

headers = {
    "Authorization": f"ApiKey {API_KEY}",
    "Content-Type": "application/json"
}

def simulate_ssh_brute_force(attempts=6):
    attacker_ip = "185.220.101.45"
    target_host = "SOC-Lab-Security"
    target_user = "root"

    print(f"[*] Starting SSH Brute Force simulation from {attacker_ip} against {target_host}...")

    for i in range(1, attempts + 1):
        event_payload = {
            "@timestamp": datetime.now(timezone.utc).isoformat(),
            "event": {
                "kind": "event",
                "category": ["authentication"],
                "type": ["start"],
                "outcome": "failure",
                "action": "ssh_login"
            },
            "source": {
                "ip": attacker_ip
            },
            "host": {
                "name": target_host
            },
            "user": {
                "name": target_user
            },
            "message": f"Failed password for {target_user} from {attacker_ip} port 5432{i} ssh2"
        }

        try:
            response = requests.post(ELASTIC_URL, json=event_payload, headers=headers, timeout=10)
            if response.status_code == 201 or response.status_code == 200:

                print(f"[+] Attempt {i}/{attempts}: Failed SSH login event indexed successfully.")
            else:
                print(f"[!] Error indexing event: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[!] Connection error: {e}")

        time.sleep(1)

    print("[*] Simulation finished. Elastic SIEM rule 'SSH Brute Force Detection' will trigger within 1 minute.")

if __name__ == "__main__":
    simulate_ssh_brute_force()
