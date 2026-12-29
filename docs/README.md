# End-to-End Implementation & Verification Evidence

Screenshots of the detection rules in **Elastic Security**, the alert payload, the **Shuffle SOAR** workflow and the email notification. Test results are from the SSH run on December 29, 2026 (Riyadh time).

## 1. System Architecture
![System Architecture](0-system-architecture.png.png)

## 2. Elastic Security Configuration

### Active Detection Rules
![Detection Rules](1-elastic-detection-rules..png)

### KQL Query
![KQL Query](1b-elastic-custom-kql-query..png)

### Webhook Payload
Alert fields are read through `{{#context.alerts}}`.

![Webhook Payload](2-elastic-webhook-payload..png)

## 3. Connector Execution Log
The webhook action succeeded (Succeeded: 1, Failed: 0).

![Connector Log](6-elastic-connector-logs..png)

## 4. Shuffle SOAR

### Workflow Design
![Workflow Design](7-shuffle-workflow-design..png)

### Execution Input and Email Action
All alert fields were received and the email was sent (`"success": true`).

![Execution](9-shuffle-execution-input..png)

### Email Notification
![Email](10-email-alert-notification..png)
