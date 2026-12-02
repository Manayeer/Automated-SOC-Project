
# Elasticsearch Detection Rules & Integration

This directory contains the configuration files, detection rules, and integration details for **Elastic (Elasticsearch & Kibana)** as the SIEM component in the Automated SOC Project.

## Role in the Architecture
* **Log Ingestion & Indexing:** Collects and indexes security events and simulated attack logs for monitoring.
* **Detection Rules (Kibana SIEM):** Defines custom detection rules to identify suspicious activities and generate security alerts.
* **SOAR Integration (Shuffle):** Connects Elasticsearch with Shuffle workflows to automate alert retrieval, enrichment, and incident response.

## Integration Overview
1. **Elasticsearch / Kibana:** Generates alerts based on configured SIEM detection rules.
2. **Shuffle Connector:** Uses the Elasticsearch app in Shuffle (with the server endpoint and authentication credentials) to query and fetch triggered alerts (`List Alerts` / `Search`).
3. **Automated Response:** Passes alert details downstream in the Shuffle playbook for automated analysis and notification.

