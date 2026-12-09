# Project Documentation & Execution Proofs

This directory contains the system architecture diagram, technical code documentation, and step-by-step execution screenshots demonstrating the end-to-end automated incident response workflow.

* 📄 **Detailed Configurations & Payloads:** View [Code-Documentation.md](./Code-Documentation.md)

---

## 1. System Architecture
End-to-end cloud architecture showing log ingestion into Elastic SIEM, webhook alert forwarding, and automated email notification via Shuffle Cloud SOAR.

![System Architecture](./0-system-architecture.png.png)

---

## 2. Elastic Security Detection & Alert Forwarding

### Detection Rules Configuration
Active SIEM detection rules (`SOC Alert to Shuffle` and `SOC GraduationProject Test - SIEM`) configured with `High` severity.

![Elastic Detection Rules](./1-elastic-detection-rules.png.png)

### Webhook Action Payload
JSON payload configured inside the Elastic rule action to forward structured incident details via `HTTP POST`.

![Elastic Webhook Payload](./2-elastic-webhook-payload.png.png)

### Webhook Connector Execution Logs
Connector execution logs confirming successful alert delivery (`Succeeded: 2, Failed: 0`) to Shuffle Cloud SOAR.

![Elastic Connector Logs](./3-elastic-connector-logs.png.png)

---

## 3. Shuffle Cloud SOAR Automation & Response

### Automated Response Workflow (`SOC-Alert-Response`)
Cloud SOAR workflow connecting the incoming `Webhook_1` trigger to the `Email_1` (`send_email_smtp`) action node.

![Shuffle Workflow Design](./4-shuffle-workflow-design.png.png)

### Workflow Execution History
Shuffle execution logs verifying successful reception and processing of incoming Elastic SIEM alerts.

![Shuffle Workflow Runs](./5-shuffle-workflow-runs.png.png)

---

## 4. Final Incident Notification

### Automated Email Alert (Gmail SMTP)
Formatted security alert automatically delivered to the SOC analyst's inbox via SMTP (Port `587`).

![Email Alert Notification](./6-email-alert-notification.png.png)

