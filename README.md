# Automated Cloud SOC Project

A cloud-based Security Operations Center (SOC) graduation project demonstrating automated threat detection, webhook alert forwarding, and incident notification using **Elastic Cloud (SIEM)** and **Shuffle Cloud (SOAR)**.

**Prepared by:** Munirah Fahad Al-Mutairi & Nouf Abdulaziz Al-Duwaish  
**Supervised by:** Ms. Noura Al-Mutairi *(Cybersecurity Department — 2026)*


---

## System Architecture

```mermaid
flowchart LR
    subgraph Lab["1. Simulation & Target"]
        Event(["🚨 Simulated Alert Event"])
        Target["🖥️ Target Environment<br/>(SOC-Lab-Security)"]
        Event --> Target
    end

    subgraph SIEM["2. Cloud SIEM (Elastic)"]
        Elastic[("🗄️ Elastic Security<br/>Detection Rules (High)")]
        Connector["🔗 Webhook Connector<br/>(Shuffle-SOC-Webhook)"]
        Elastic --> Connector
    end

    subgraph SOAR["3. Cloud SOAR (Shuffle)"]
        Trigger(["⚡ Webhook Trigger"])
        Playbook["⚙️ SOC-Alert-Response"]
        MailNode["📧 Email Node (SMTP)"]
        Trigger --> Playbook --> MailNode
    end

    subgraph Notify["4. Analyst Notification"]
        Server["☁️ Gmail SMTP<br/>(https://gmail.com : 587)"]
        Analyst(["👩‍💻 SOC Analyst Inbox"])
        Server --> Analyst
    end

    Target -->|"Log Ingestion"| Elastic
    Connector -->|"JSON Payload (POST)"| Trigger
    MailNode -->|"Automated Email"| Server

    style Lab fill:#f8f9fa,stroke:#adb5bd,stroke-width:2px
    style SIEM fill:#e7f5ff,stroke:#339af0,stroke-width:2px
    style SOAR fill:#f3f0ff,stroke:#7950f2,stroke-width:2px
    style Notify fill:#ebfbee,stroke:#40c057,stroke-width:2px
```

---

## Repository Contents

* 📁 **[attack-simulation/](./attack-simulation/)** — Test scenarios and sample JSON events used to trigger SIEM rules.
* 📁 **[docs/](./docs/)** — System architecture, execution screenshots, and [Code Documentation](./docs/Code-Documentation.md).
* 📁 **[elastic-config/](./elastic-config/)** — Exported Elastic detection rules and webhook connector settings.
* 📁 **[research/](./research/)** — Academic graduation research paper.
* 📁 **[shuffle-workflows/](./shuffle-workflows/)** — Exported Shuffle SOAR response workflow (`SOC-Alert-Response.json`).

---

## Cloud Implementation Workflow

1. **Detection Rules (Elastic Security):** Configured scheduled detection rules (`SOC Alert to Shuffle` and `SOC GraduationProject Test - SIEM`) running every 5 minutes with `High` severity.
2. **Webhook Integration:** Created the `Shuffle-SOC-Webhook` connector to forward structured JSON alert payloads via `HTTP POST`.
3. **SOAR Automation (Shuffle Cloud):** Built the `SOC-Alert-Response` workflow triggered by the incoming webhook to parse dynamic alert variables (`\$exec.*`).
4. **Automated Notification:** Configured the SMTP action node (`https://gmail.com`, port `587`) to deliver formatted security alerts directly to the analyst's inbox.

