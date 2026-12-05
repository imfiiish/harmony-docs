---
title: "How do I obtain a wakelock to prevent system sleep?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faq-basics-service-kit-16
fileName: faq-basics-service-kit-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Basic Functions > Basic Services"
updated: "2026-05-15 01:46:52"
---
# How do I obtain a wakelock to prevent system sleep?

Call the **runningLock.create** API to create a **RunningLock** object. Call the [hold()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-runninglock#hold9) API to set the duration for locking and holding the **RunningLock** object. During this period, the system does not sleep. After the duration expires, if no other **RunningLock** object is set, the **RunningLock** object is automatically released, and the system sleeps.

**Reference**

[@ohos.runningLock (RunningLock)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-runninglock)
