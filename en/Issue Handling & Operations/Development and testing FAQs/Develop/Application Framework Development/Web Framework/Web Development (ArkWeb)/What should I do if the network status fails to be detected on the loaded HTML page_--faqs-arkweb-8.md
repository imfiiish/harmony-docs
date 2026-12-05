---
title: "What should I do if the network status fails to be detected on the loaded HTML page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-8
fileName: faqs-arkweb-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:49"
---
# What should I do if the network status fails to be detected on the loaded HTML page?

**Symptom**

When **window.navigator.onLine** is used on the HTML page to obtain the network status, the value is **false** no matter the network connection is set up or not.

**Solution**

Request the **ohos.permission.GET_NETWORK_INFO** permission for the application. This permission allows an application to obtain network information.

**Reference**

[ohos.permission.GET_NETWORK_INFO](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionget_network_info)
