---
title: "What should I do if error 201 is reported when calling a vibrator API?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-sensor-service-1
fileName: faqs-sensor-service-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Hardware > Sensor Service Kit"
updated: "2026-05-15 01:46:47"
---
# What should I do if error 201 is reported when calling a vibrator API?

**Symptom**

Error 201 is reported if an error occurs when calling an API of the vibrator module. The error message is as follows:

"vibrate fail, error.code: 201 error.message: NaN"

**Solution**

Permission verification failed. You must apply for the **ohos.permission.VIBRATE** permission.

**Reference**

[Application Permission Management Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview)
