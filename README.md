# Automated Cloud-Based Security Operations Center (SOC)

**Authors:** Monirah Fahad Al-Mutairi, Nouf Abdulaziz Al-Duwaish  
**Tech Stack:** Elastic Security (Cloud SIEM), Shuffle Cloud SOAR, Python, SMTP

---

## Project Overview
This project demonstrates the design and implementation of an **Automated Cloud Security Operations Center (SOC)** integrating **Elastic Security** for real-time threat detection and **Shuffle Cloud SOAR** for automated incident response and alerting. By using custom KQL detection rules, dynamic event extraction and an automated playbook, the system sends the alert details to the SOC analyst without manual forwarding.

---

## System Architecture
![System Architecture](docs/0-system-architecture.png.png)

1. **Telemetry & Attack Simulation:** Test security events (failed SSH login and PowerShell execution) are indexed into `logs-test-soc`. The verified runs used Kibana Console; Python simulation scripts are also provided.
2. **Detection & Dynamic Forwarding (Elastic SIEM):** Custom KQL detection rules evaluate incoming events every 1 minute and extract dynamic context fields (`alert_name`, `severity`, `source_ip`, `host`, `user`, `status`, `timestamp`) via Mustache variables to `Shuffle-SOC-Webhook`.
3. **Automated Orchestration (Shuffle SOAR):** The `SOC-Alert-Response` workflow receives the dynamic JSON payload via Webhook trigger and executes an automated email notification playbook.
4. **Incident Notification:** Formatted security alerts are delivered to the SOC analyst's inbox via SMTP.

---

## Repository Structure

| Directory / File | Description |
| :--- | :--- |
| [`attack-simulation/`](attack-simulation/) | Executable Python simulation scripts (`ssh_brute_force_sim.py`, `suspicious_command_sim.py`) and testing documentation. |
| [`docs/`](docs/) | Chronological screenshots proving end-to-end execution (`docs/README.md`) and detailed technical configuration guide (`docs/Code-Documentation.md`). |
| [`elastic-config/`](elastic-config/) | Exported Elastic SIEM custom KQL detection rules (`SSH Brute Force Detection`, `Suspicious Command Execution Detection`) and dynamic Webhook connector configuration. |
| [`presentation/`](presentation/) | Final graduation project presentation slides (`Cloud_Based_Automated_SOC_Presentation.pdf`). |
| [`research/`](research/) | Academic graduation research paper (`Cloud_Based_Automated_SOC_Research_Final.pdf`) documenting the methodology, architecture, implementation, and evaluation results. |
| [`shuffle-workflows/`](shuffle-workflows/) | Exported & sanitized Shuffle SOAR workflow (`SOC-Alert- Response.json`) configured with dynamic execution variables (`$exec.*`). |

---

## Key Improvements & Verification Highlights
* **Targeted KQL Detection:** Replaced broad wildcard queries (`*`) with event-based KQL rules (`event.category : "authentication" and event.outcome : "failure"` and `process.name : (...)`).
* **Dynamic Context Extraction:** Alert fields are read through `{{#context.alerts}}` (`{{source.ip}}`, `{{host.name}}`, `{{user.name}}`, `{{event.outcome}}`).
* **End-to-End Verification (Dec 2026):** Both rules delivered an email with all fields populated. In the SSH test, the workflow completed about 6 seconds after the alert action, excluding the 1-minute rule interval.
* **Current Limitations:** No automated containment; the SSH rule alerts on any single failed login (a threshold rule is future work).
