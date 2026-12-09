#Attack Simulation Scripts.
# Attack Simulation & Alert Testing

This directory documents the lightweight simulation and testing methodology used to validate detection rules in **Elastic Security** and trigger automated responses in **Shuffle SOAR**.

## Test Scenarios Executed

### 1. SIEM Test Event Ingestion (`logs-test-soc`)
To verify log ingestion and rule evaluation, a test security event was indexed into Elasticsearch under the `logs-test-soc` index. This triggered the **`SOC GraduationProject Test - SIEM`** detection rule (Severity: `High`).

**Sample Event Structure:**
```json
{
  "@timestamp": "2026-12-02T11:50:00Z",
  "event": {
    "kind": "alert",
    "category": "intrusion_detection",
    "severity": 3
  },
  "message": "Simulated security alert event for SOC lab testing",
  "host": {
    "name": "SOC-Lab-Security"
  }
}
```

### 2. Simulated Brute Force Alert (`SSH Brute Force Attempt`)
To test end-to-end alert forwarding with structured incident fields, the **`SOC Alert to Shuffle`** rule was triggered to simulate a high-severity SSH brute force attempt targeting `SOC-Lab-Security` from `192.168.1.50`.

**Forwarded Alert Payload:**
```json
{
  "alert_name": "SSH Brute Force Attempt",
  "severity": "high",
  "source_ip": "192.168.1.50",
  "host": "SOC-Lab-Security",
  "status": "test"
}
```

## Verification Flow
1. Events are evaluated every **5 minutes** by the active Elastic SIEM detection rules.
2. Upon matching, the **`Shuffle-SOC-Webhook`** connector sends an `HTTP POST` request to Shuffle Cloud SOAR.
3. Shuffle executes the **`SOC-Alert-Response`** workflow and delivers the formatted alert via SMTP email.
