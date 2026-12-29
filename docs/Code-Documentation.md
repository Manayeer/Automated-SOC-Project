# ملف الأكواد والتكوينات البرمجية (Code Documentation)
**عنوان المشروع:** تصميم وتنفيذ مركز عمليات أمنية مؤتمت في البيئة السحابية (Automated Cloud SOC)  
**إعداد الطالبات:** منيرة فهد المطيري، نوف عبدالعزيز الدويش

---

## مقدمة
يستعرض هذا الملف جميع التكوينات البرمجية (Configurations)، واستعلامات الاكتشاف المخصصة (Custom KQL Queries)، وحزم البيانات الديناميكية (Dynamic Payloads)، وأكواد محاكاة الهجمات المستخدمة في بناء وربط بيئة مركز العمليات الأمنية المؤتمت (Automated SOC) في السحابة، بدءاً من رصد التهديد في منصة **Elastic Security**، مروراً بأتمتة الاستجابة عبر **Shuffle Cloud SOAR**، ووصولاً إلى إرسال الإشعارات الفورية عبر البريد الإلكتروني.

---

## 1. إعدادات الموصل (Elastic Security Webhook Connector)
تُستخدم هذه الإعدادات لإنشاء قناة اتصال لإرسال التنبيهات تلقائياً من نظام الرصد (**Elastic Security**) إلى منصة الأتمتة (**Shuffle SOAR**):

* **Connector Name:** `Shuffle-SOC-Webhook`
* **Connector ID:** `shuffle-soc-webhook`
* **HTTP Method:** `POST`
* **Endpoint URL:** `https://shuffler.io/api/v1/hooks/webhook_9489****` *(تم إخفاء آخر الخانات لأغراض أمنية)*
* **Authentication:** `None`

---

## 2. قواعد الاكتشاف المخصصة وحزم البيانات الديناميكية (Elastic Detection Rules & Dynamic Payload)

تم استبدال الاستعلام العام (`*`) بشروط اكتشاف دقيقة باستخدام لغة **KQL** مع تفعيل الاستخراج التلقائي لبيانات الحدث عبر متغيرات Mustache الديناميكية بدلاً من القيم الثابتة:

### أ. القاعدة الأولى: اكتشاف هجمات تخمين كلمات المرور (`SSH Brute Force Detection`)
* **استعلام البحث المخصص (Custom KQL Query):**
  ```kql
  event.category : "authentication" and event.outcome : "failure"
  ```
* **فترة التقييم (Schedule Interval):** كل دقيقة (`1m`)

### ب. القاعدة الثانية: اكتشاف تنفيذ الأوامر المشبوهة (`Suspicious Command Execution Detection`)
* **استعلام البحث المخصص (Custom KQL Query):**
  ```kql
  process.name : ("powershell.exe" or "cmd.exe" or "whoami.exe" or "nc.exe")
  ```
* **فترة التقييم (Schedule Interval):** كل دقيقة (`1m`)

### ج. كود حزمة البيانات الديناميكية المرسلة (Dynamic Webhook Action Payload)
يُضاف هذا الكود بصيغة JSON داخل قسم الإجراءات (**Actions**) لاستخراج بيانات كل تنبيه تلقائياً من السجل الأمني الفعلي:

```
{
  "alert_name": "{{rule.name}}",
  "severity": "{{context.rule.severity}}",
  {{#context.alerts}}
  "source_ip": "{{source.ip}}",
  "host": "{{host.name}}",
  "user": "{{user.name}}",
  "status": "{{event.outcome}}",
  {{/context.alerts}}
  "timestamp": "{{date}}"
}
```

**Action frequency:** `Summary of alerts` — `Per rule run`

---

## 3. إعدادات مسار العمل وعقدة البريد (Shuffle Cloud SOAR)
تُوضح البيانات التالية إعدادات مسار العمل المؤتمت وعقدة الإرسال البريدي (**SMTP**) داخل منصة **Shuffle**:

* **Workflow Name:** `SOC-Alert-Response`
* **Trigger:** `Webhook`
* **Action Node:** `Email 1` (`Send email smtp`)
* **SMTP Host:** `smtp.gmail.com`
* **SMTP Port:** `587`
* **Username / Recipient:** `soc-analyst@example.com` *(تم استبدال البريد الفعلي لأغراض الخصوصية)*
* **Subject:** `SOC Security Alert`

### قالب نص الرسالة (Email Body Template):
```text
Alert: \$exec.alert_name

Severity: \$exec.severity

Source IP: \$exec.source_ip

Host: \$exec.host

User: \$exec.user

Status: \$exec.status

Time: \$exec.timestamp
```

---

## 4. جدول المتغيرات الديناميكية (Shuffle Execution Variables)
يوضح الجدول التالي التوافق التام بين أسماء الحقول المستخرجة تلقائياً من **Elastic Security** والمتغيرات المقابلة لها في **Shuffle SOAR**:

| المتغير في Shuffle | الحقل المستخرج من Elastic | الوصف الوظيفي |
| :--- | :--- | :--- |
| `$exec.alert_name` | `alert_name` (`{{rule.name}}`) | عرض اسم قاعدة الاكتشاف التي أطلقت التنبيه تلقائياً. |
| `$exec.severity` | `severity` (`{{context.rule.severity}}`) | توضيح مستوى خطورة التنبيه (`high`). |
| `$exec.source_ip` | `source_ip` (`{{source.ip}}` داخل `{{#context.alerts}}`) | استخراج عنوان IP الفعلي لمصدر الهجوم من الحدث الأمني (مثل `185.220.101.45`). |
| `$exec.host` | `host` (`{{host.name}}` داخل `{{#context.alerts}}`) | استخراج اسم الخادم أو الجهاز المستهدف تلقائياً (`SOC-Lab-Security`). |
| `$exec.user` | `user` (`{{user.name}}` داخل `{{#context.alerts}}`) | تحديد اسم حساب المستخدم المستهدف في محاولة الاختراق (`root`). |
| `$exec.status` | `status` (`{{event.outcome}}` داخل `{{#context.alerts}}`) | بيان نتيجة أو حالة الحدث الأمني المرصود (`failure`). |
| `$exec.timestamp` | `timestamp` (`{{date}}`) | توثيق الطابع الزمني الدقيق لانطلاق التنبيه. |

---

## 5. أكواد محاكاة الهجمات البرمجية (Attack Simulation Scripts)
تم تطوير سكربتات برمجية بلغة **Python** داخل مجلد `attack-simulation/` لإرسال أحداث أمنية واقعية إلى فهرس `logs-test-soc` في Elasticsearch لاختبار النظام. **ملاحظة:** الاختبار الموثق في البحث (29 ديسمبر 2026) نُفذ بإدخال الأحداث من Kibana Console:

* **`ssh_brute_force_sim.py`:** يحاكي سلسلة محاولات تسجيل دخول فاشلة متتالية عبر بروتوكول SSH من عنوان خارجي (`185.220.101.45`) لاختبار قاعدة `SSH Brute Force Detection`.
* **`suspicious_command_sim.py`:** يحاكي تشغيل أوامر مشبوهة عبر `powershell.exe` لاختبار قاعدة `Suspicious Command Execution Detection`.

---

## الخاتمة
تُظهر هذه التكوينات والأكواد البرمجية التكامل الفعلي بين منصات الرصد السحابية وأدوات الأتمتة في اكتشاف الأحداث المشبوهة، واستخراج بيانات الحوادث ديناميكياً، وإبلاغ المحلل تلقائياً.
