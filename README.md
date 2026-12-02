# Automated SOC Project (Cloud-Based)

Cloud-based Automated Security Operations Center (SOC) graduation project focused on lightweight detection, alert forwarding, and automated incident response workflows using **Elasticsearch** and **Shuffle SOAR**.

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
