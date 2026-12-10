
```mermaid
flowchart TD
    subgraph Lab["1. بيئة المحاكاة والهدف"]
        Attacker(["🚨 محاكاة الهجوم<br/>(SSH Brute Force)"])
        Target["🖥️ الخادم المستهدف<br/>(SOC-Lab-Security)<br/>+ وكيل Elastic Agent"]
        Attacker -->|"1. حركة مرور خبيثة"| Target
    end

    subgraph SIEM["2. الرصد والتحليل (Elastic Stack)"]
        Elastic[("🗄️ Elasticsearch & Kibana<br/>قاعدة الرصد: SSH Brute Force")]
        WebhookOut["🔗 موصل التنبيهات<br/>(Shuffle-SOC-Webhook)"]
        Elastic --> WebhookOut
    end

    subgraph SOAR["3. الأتمتة والاستجابة (Shuffle SOAR)"]
        Trigger(["⚡ مستقبل الإشعار<br/>(Webhook Trigger)"])
        Workflow["⚙️ مسار العمل:<br/>SOC-Alert-Response"]
        EmailNode["📧 عقدة الإرسال البريدي:<br/>Send Email (SMTP)"]
        Trigger --> Workflow --> EmailNode
    end

    subgraph Response["4. الإبلاغ والاستجابة للحادث"]
        SMTP["☁️ خادم البريد (Gmail SMTP)<br/>(https://gmail.com : 587)"]
        Analyst(["👩‍💻 محلل الأمن السيبراني<br/>يستلم تفاصيل التنبيه"])
        SMTP --> Analyst
    end

    Target -->|"2. جمع السجلات (Logs)"| Elastic
    WebhookOut -->|"3. إرسال حزمة JSON<br/>(HTTPS POST)"| Trigger
    EmailNode -->|"4. إشعار مؤتمت"| SMTP

    style Lab fill:#f8f9fa,stroke:#adb5bd,stroke-width:2px
    style SIEM fill:#e7f5ff,stroke:#339af0,stroke-width:2px
    style SOAR fill:#f3f0ff,stroke:#7950f2,stroke-width:2px
    style Response fill:#ebfbee,stroke:#40c057,stroke-width:2px
```
