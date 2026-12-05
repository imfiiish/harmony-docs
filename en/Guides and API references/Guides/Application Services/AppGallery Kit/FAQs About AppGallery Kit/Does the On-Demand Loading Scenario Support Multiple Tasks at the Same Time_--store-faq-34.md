---
title: "Does the On-Demand Loading Scenario Support Multiple Tasks at the Same Time?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-faq-34
fileName: store-faq-34
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > FAQs About AppGallery Kit"
updated: "2026-12-02 11:49:22"
---
# Does the On-Demand Loading Scenario Support Multiple Tasks at the Same Time?

No. Only one on-demand distribution task can exist at a time for the same app.

**Solution**

1. The **fetchModules** API supports simultaneous download and installation of multiple modules. You can use this API to combine multiple tasks into one.
2. Use the **on** API to listen for the download and installation status of the previous task. After the installation is successful, initiate the next task.
