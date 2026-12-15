# End-to-End Implementation & Verification Evidence

This directory provides visual documentation and chronological proof validating the custom detection rules in **Elastic Security**, dynamic alert extraction, automated playbook execution in **Shuffle SOAR**, and final **SMTP email notification**.

---

## 1. System Architecture
![System Architecture](0-system-architecture.png)
*High-level architecture illustrating telemetry ingestion, custom SIEM detection rules, dynamic webhook forwarding, and automated SOAR response.*

---

## 2. Elastic Security Configuration (Custom Rules & Dynamic Payload)

### Step 2.1: Active Custom Detection Rules
![Elastic Detection Rules](1-elastic-detection-rules.png)
*Custom detection rules (`SSH Brute Force Detection` and `Suspicious Command Execution Detection`) enabled in Elastic SIEM with `Succeeded` execution status.*

### Step 2.2: Specific KQL Detection Query
![Elastic Custom KQL Query](1b-elastic-custom-kql-query.png)
*Targeted KQL query (`event.category : "authentication" and event.outcome : "failure"`) replacing broad wildcard searches to minimize false positives.*

### Step 2.3: Dynamic Webhook Payload Mapping
![Elastic Webhook Payload](2-elastic-webhook-payload.png)
*Webhook connector configured with dynamic Elastic Mustache variables (`{{rule.name}}`, `{{context.alert.source.ip}}`, `{{context.alert.host.name}}`, `{{context.alert.user.name}}`) instead of hardcoded values.*

---

## 3. Alert Detection & Connector Execution Logs

### Step 3.1: Alert Summary & Severity
![Elastic Alerts Summary](3-elastic-alerts-summary.png)
*High-severity security alert (`SSH Brute Force Detection`) generated in Elastic SIEM.*

### Step 3.2: Extracted Incident Context & Trigger Timestamp
![Elastic Alert Details](4-elastic-alert-details.png)
*Alert details showing automated extraction of incident entities (`host.name: SOC-Lab-Security`, `user.name: root`) from the simulated attack event.*

![Elastic Alert Triggered](4-elastic-alert-triggered.png)
*Exact trigger timestamp (`Dec 13, 2026 @ 21:46:26.796`) confirming real-time detection.*

### Step 3.3: Source IP Extraction
![Elastic Alert Source IP](5-elastic-alert-source-ip.png)
*Extracted attacker IP (`source.ip: 185.220.101.45`) captured from the telemetry log.*

### Step 3.4: Webhook Forwarding Confirmation
![Elastic Connector Logs](6-elastic-connector-logs.png)
*Elastic Connector execution log confirming successful HTTP POST delivery (`Succeeded` at `21:46:29.686`) to Shuffle SOAR.*

---

## 4. Shuffle SOAR Workflow & Email Delivery

### Step 4.1: Automated Response Workflow Design
![Shuffle Workflow Design](7-shuffle-workflow-design.png)
*Active Shuffle SOAR workflow connecting the incoming Elastic Webhook trigger to the SMTP Email notification node.*

### Step 4.2: Chronological Workflow Execution Runs
![Shuffle Workflow Runs](8-shuffle-workflow-runs.png)
*Shuffle execution history confirming receipt of the webhook at `21:46:29` with zero errors (`1 + 0 = 1`).*

### Step 4.3: Dynamic JSON Input & SMTP Action Output
![Shuffle Execution Input](9-shuffle-execution-input.png)
*Execution details verifying receipt of dynamic JSON fields (`SSH Brute Force Detection`, `185.220.101.45`) and successful email dispatch (`"success": true`).*

### Step 4.4: Final Incident Email Notification
![Email Alert Notification](10-email-alert-notification.png)
*Formatted incident alert email delivered to the SOC analyst inbox containing matching real-time incident details.*
