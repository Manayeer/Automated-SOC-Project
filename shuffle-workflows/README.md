# Shuffle SOAR Automated Workflows

This directory contains the exported automated incident response workflow used in **Shuffle Cloud SOAR**.

## Included Workflow
* **`SOC-Alert-Response.json`**: Receives incoming security alerts from Elastic SIEM via a Webhook trigger (`Webhook_1`) and automatically sends a formatted email alert (`Email_1`) via SMTP.

## How to Import
1. Log in to **Shuffle Cloud** (`shuffler.io`) and navigate to **Workflows**.
2. Click **Import Workflow** and upload `SOC-Alert-Response.json`.
3. Open the **Email** node (`Email_1`) and update the SMTP credentials (`username`, `password`, `recipient`) with your own details.
4. Copy the generated **Webhook URL** from `Webhook_1` and paste it into your Elastic SIEM connector.
5. Save and activate the workflow.

