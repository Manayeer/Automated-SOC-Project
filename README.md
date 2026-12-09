# Automated SOC Project (Cloud-Based)

Cloud-based Automated Security Operations Center (SOC) graduation project focused on lightweight detection, alert forwarding, and automated incident response workflows using **Elasticsearch** and **Shuffle SOAR**.
## System Architecture

```mermaid
flowchart LR
    subgraph Lab["1. Attack Simulation & Target Environment"]
        Attacker(["🚨 Attack Simulation<br/>(SSH Brute Force)"])
        Target["🖥️ Target Host<br/>(SOC-Lab-Security)<br/>+ Elastic Agent"]
        Attacker -->|"1. Malicious Traffic"| Target
    end

    subgraph SIEM["2. Detection & Analysis (Elastic Stack)"]
        Elastic[("🗄️ Elasticsearch & Kibana<br/>Detection Rule: SSH Brute Force")]
        WebhookOut["🔗 Webhook Connector<br/>(Shuffle-SOC-Webhook)"]
        Elastic --> WebhookOut
    end

    subgraph SOAR["3. Cloud SOAR Automation (Shuffle)"]
        Trigger(["⚡ Webhook Trigger"])
        Workflow["⚙️ Workflow:<br/>SOC-Alert-Response"]
        EmailNode["📧 Action Node:<br/>Send Email (SMTP)"]
        Trigger --> Workflow --> EmailNode
    end

    subgraph Response["4. Incident Notification"]
        SMTP["☁️ Gmail SMTP Server<br/>(https://gmail.com)"]
        Analyst(["👩‍💻 SOC Analyst<br/>Receives Formatted Alert"])
        SMTP --> Analyst
    end

    Target -->|"2. Log Ingestion"| Elastic
    WebhookOut -->|"3. JSON Payload<br/>(HTTPS POST)"| Trigger
    EmailNode -->|"4. Automated Alert"| SMTP

    style Lab fill:#f8f9fa,stroke:#adb5bd,stroke-width:2px
    style SIEM fill:#e7f5ff,stroke:#339af0,stroke-width:2px
    style SOAR fill:#f3f0ff,stroke:#7950f2,stroke-width:2px
    style Response fill:#ebfbee,stroke:#40c057,stroke-width:2px
```


## Tech Stack
* **SIEM & Log Management:** Elasticsearch & Kibana (Elastic Stack)
* **SOAR & Automation:** Shuffle SOAR
* **Containerization:** Docker & Docker Compose
* **Testing & Simulation:** Custom lightweight attack-simulation scripts

## Repository Structure
* `attack-simulation/` — Lightweight scripts for generating test security events.
* `docs/` — Architecture diagrams, implementation plan, and execution screenshots.
* `elastic-config/` — Detection rules and alert integration settings for Elasticsearch.
* `research/` — Research paper and project documentation.
* `shuffle-workflows/` — Automated SOAR response workflows.

## Lab Setup & Execution Overview
1. **Configure System Prerequisites:** Ensure Docker and Docker Compose are installed, disable swap (`sudo swapoff -a`), and set `vm.max_map_count=262144` for Elasticsearch/OpenSearch containers.
2. **Deploy Elastic Stack:** Launch Elasticsearch and Kibana using Docker Compose, configure authentication credentials, and verify detection rules in Kibana SIEM.
3. **Deploy Shuffle SOAR:** Start the Shuffle containers via Docker Compose (`docker compose up -d`) and access the web interface on port `3001`.
4. **Connect & Import Workflows:** Configure the Elasticsearch app connector in Shuffle with your Elastic endpoint and credentials, then import the playbooks from `shuffle-workflows/`.
5. **Run Attack Simulation:** Execute the test scripts in `attack-simulation/` to generate security events, trigger Elastic alerts, and observe automated responses in Shuffle.
