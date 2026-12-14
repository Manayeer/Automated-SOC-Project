# Attack Simulation & Alert Testing

This directory contains executable Python simulation scripts and testing methodologies used to validate custom KQL detection rules in **Elastic Security** and verify automated dynamic response workflows in **Shuffle SOAR**.

---

## Simulation Scripts

### 1. SSH Brute Force Simulation (`ssh_brute_force_sim.py`)
Simulates multiple failed SSH authentication attempts (`event.category: "authentication"` and `event.outcome: "failure"`) originating from an external IP (`185.220.101.45`) targeting `SOC-Lab-Security`.
* **Triggered Rule:** `SSH Brute Force Detection`
* **Dynamic Fields Extracted:** `alert_name`, `severity`, `source_ip`, `host`, `user`, `status`, `timestamp`

### 2. Suspicious Command Execution Simulation (`suspicious_command_sim.py`)
Simulates the execution of an encoded PowerShell process (`process.name: "powershell.exe"`) on the monitored host.
* **Triggered Rule:** `Suspicious Command Execution Detection`
* **Dynamic Fields Extracted:** `alert_name`, `severity`, `source_ip`, `host`, `user`, `status`, `timestamp`

---

## How to Run the Simulation

### Prerequisites
Install the required Python HTTP library:
```bash
pip install requests
```

### Configuration & Execution
1. Open the desired script (`ssh_brute_force_sim.py` or `suspicious_command_sim.py`).
2. Replace `YOUR_ELASTICSEARCH_ENDPOINT` and `YOUR_ELASTIC_API_KEY` with your Elastic Cloud credentials.
3. Run the script from your terminal:
```bash
python ssh_brute_force_sim.py
```

---

## End-to-End Verification Flow
1. **Log Ingestion:** The Python script indexes realistic security telemetry events into the `logs-test-soc` index in Elasticsearch.
2. **Rule Evaluation:** Elastic SIEM evaluates the custom KQL rules every 1 minute and generates a High-severity alert with dynamic event context.
3. **SOAR Forwarding:** The `Shuffle-SOC-Webhook` connector forwards the dynamic JSON payload via HTTP POST to Shuffle Cloud SOAR.
4. **Automated Notification:** Shuffle executes the `SOC-Alert-Response` workflow and sends a formatted incident email containing the extracted alert details.
