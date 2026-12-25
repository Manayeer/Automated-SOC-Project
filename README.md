# Automated Cloud-Based Security Operations Center (SOC)

**Authors:** Monirah Fahad Al-Mutairi, Nouf Abdulaziz Al-Duwaish  
**Tech Stack:** Elastic Security (Cloud SIEM), Shuffle Cloud SOAR, Python, SMTP

---

## Project Overview
This project demonstrates the design and implementation of an **Automated Cloud Security Operations Center (SOC)** integrating **Elastic Security** for real-time threat detection and **Shuffle Cloud SOAR** for automated incident response and alerting. By replacing manual alert triage with custom KQL detection rules, dynamic event extraction, and automated playbooks, the system significantly reduces Mean Time to Respond (MTTR).

---

## System Architecture
![System Architecture](docs/0-system-architecture.png.png)

1. **Telemetry & Attack Simulation:** Executable Python scripts index realistic security events (SSH Brute Force and Suspicious Command Execution) into Elasticsearch (`logs-test-soc`).
2. **Detection & Dynamic Forwarding (Elastic SIEM):** Custom KQL detection rules evaluate incoming events every 1 minute and extract dynamic context fields (`alert_name`, `severity`, `source_ip`, `host`, `user`, `status`, `timestamp`) via Mustache variables to `Shuffle-SOC-Webhook`.
3. **Automated Orchestration (Shuffle SOAR):** The `SOC-Alert-Response` workflow receives the dynamic JSON payload via Webhook trigger and executes an automated email notification playbook.
4. **Incident Notification:** Formatted security alerts are delivered in real time to the SOC analyst's inbox via SMTP.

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
* **Targeted KQL Detection:** Replaced broad wildcard queries (`*`) with specific event-based KQL rules (`event.category : "authentication" and event.outcome : "failure"` and `process.name : (...)`) to eliminate false positives.
* **Dynamic Context Extraction:** Eliminated hardcoded alert payloads in favor of dynamic Elastic variables (`{{rule.name}}`, `{{context.alert.source.ip}}`, `{{context.alert.host.name}}`, `{{context.alert.user.name}}`).
* **End-to-End Chronological Proof:** Verified real-time alert generation in Elastic SIEM (`21:46:26`), webhook delivery (`21:46:29`), Shuffle workflow execution, and final email delivery with matching incident attributes.
