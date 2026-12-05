---
title: "Does AppStorage allow for object sharing between threads? If not, what is the recommended alternative?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-49
fileName: faqs-arkui-49
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:58"
---
# Does AppStorage allow for object sharing between threads? If not, what is the recommended alternative?

AppStorage supports state sharing between multiple UIAbility instances in the main thread of an application. However, AppStorage does not allow for data sharing between threads as it is UI-thread specific. Currently, there is no alternative for sharing AppStorage across threads.

**Reference**

[AppStorage: Storing Application-wide UI State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage)
