# Elasticsearch Detection Rules & Integration

This directory contains the exported detection rules and webhook connector for **Elastic Security**, the SIEM component of the Automated SOC Project.

## Role in the Architecture
* **Log Ingestion & Indexing:** Test security events are indexed into `logs-test-soc`.
* **Detection Rules (Kibana SIEM):** `SSH Brute Force Detection` and `Suspicious Command Execution Detection`, running every minute.
* **SOAR Integration (Shuffle):** The rules send alert details to a Shuffle workflow through a Webhook connector.

## Integration Overview
1. **Elastic Security:** A rule matches an event and creates an alert.
2. **Webhook Connector:** `Shuffle-SOC-Webhook` sends the alert fields as JSON (HTTP POST), reading them through `{{#context.alerts}}`.
3. **Shuffle:** The workflow receives the data and emails it to the SOC analyst.

## Import Note
The webhook URL in the exported file is redacted. After importing, set the connector URL to your own Shuffle webhook.
