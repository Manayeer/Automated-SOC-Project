# ملف الأكواد والتكوينات البرمجية (Code Documentation)
**عنوان المشروع:** تصميم وتنفيذ مركز عمليات أمنية مؤتمت في البيئة السحابية (Automated Cloud SOC)
**إعداد الطالبات:** منيرة فهد المطيري، نوف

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
