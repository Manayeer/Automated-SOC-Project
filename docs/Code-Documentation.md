# ملف الأكواد والتكوينات البرمجية (Code Documentation)
**عنوان المشروع:** تصميم وتنفيذ مركز عمليات أمنية مؤتمت في البيئة السحابية (Automated Cloud SOC)
**إعداد الطالبات:** منيرة فهد المطيري، نوف عبدالعزيز الدويش ..

---

## مقدمة
يستعرض هذا الملف جميع التكوينات البرمجية (Configurations) وحزم البيانات (Payloads) المستخدمة في بناء وربط بيئة مركز العمليات الأمنية المؤتمت (Automated SOC) في السحابة، بدءاً من رصد التهديد في منصة **Elastic Security**، مروراً بأتمتة الاستجابة عبر **Shuffle Cloud SOAR**، ووصولاً إلى إرسال الإشعارات الفورية عبر البريد الإلكتروني.

---

## 1. إعدادات الموصل (Elastic Security Webhook Connector)
تُستخدم هذه الإعدادات لإنشاء قناة اتصال آمنة لإرسال التنبيهات من نظام الرصد (Elastic Security) إلى منصة الأتمتة (Shuffle):

* **Connector Name:** `Shuffle-SOC-Webhook`
* **Connector ID:** `shuffle-soc-webhook`
* **HTTP Method:** `POST`
* **Endpoint URL:** `https://shuffler.io/api/v1/hooks/webhook_9489****` *(تم إخفاء آخر الخانات لأغراض أمنية)*
* **Authentication:** `None`

---

## 2. كود التنبيه المرسل من القاعدة (Elastic Rule Action Payload)
يُضاف هذا الكود بصيغة `JSON` داخل قسم الإجراءات (**Actions**) في قاعدة الرصد الخاصة بالمشروع:
* **اسم القاعدة (Rule Name):** `SOC Alert to Shuffle`

```json
{
"alert_name": "SSH Brute Force Attempt",
"severity": "high",
"source_ip": "192.168.1.50",
"host": "SOC-Lab-Security",
"status": "test"
}
## 3. إعدادات مسار العمل وعقدة البريد (Shuffle Cloud SOAR)
تُوضح البيانات التالية إعدادات مسار العمل المؤتمت وعقدة الإرسال البريدي (SMTP) داخل منصة Shuffle:

* **Workflow Name:** `SOC-Alert-Response`
* **Trigger:** `Webhook`
* **Action Node:** `Email 1` (`Send email smtp`)
* **SMTP Host:** `smtp.gmail.com`
* **SMTP Port:** `587`
* **Username / Recipient:** `mnoor.fhd.m@gmail.com`
* **Subject:** `SOC Security Alert`


### قالب نص الرسالة (Email Body Template):
```text
Alert: $exec.alert_name

Severity: $exec.severity

Source IP: $exec.source_ip

Host: $exec.host

Status: $exec.status

```

## 4. جدول المتغيرات الديناميكية (Shuffle Execution Variables)
يوضح الجدول التالي آلية ربط الحقول المستلمة من Elastic Security وعرضها تلقائياً داخل رسالة البريد الإلكتروني:

| المتغير في Shuffle | الحقل المقابل في Elastic | الوصف الوظيفي |
| :--- | :--- | :--- |
| `$exec.alert_name` | `alert_name` | عرض اسم التهديد الأمني المرصود (`SSH Brute Force Attempt`). |
| `$exec.severity` | `severity` | توضيح مستوى خطورة التنبيه (`high`). |
| `$exec.source_ip` | `source_ip` | تحديد عنوان IP لمصدر الهجوم (`192.168.1.50`). |
| `$exec.host` | `host` | تحديد اسم الجهاز أو الخادم المستهدف (`SOC-Lab-Security`). |
| `$exec.status` | `status` | بيان حالة التنبيه وقت الإرسال (`test`). |

---

## الخاتمة
تُظهر هذه التكوينات تكامل منصات الرصد السحابية وأدوات الأتمتة في تقليص زمن الاستجابة للحوادث الأمنية (MTTR) دون الحاجة لتدخل بشري مباشر في مراحل الفرز والإبلاغ الأولي.
