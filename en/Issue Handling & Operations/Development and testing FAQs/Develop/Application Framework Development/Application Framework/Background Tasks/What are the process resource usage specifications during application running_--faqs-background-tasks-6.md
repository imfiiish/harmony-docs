---
title: "What are the process resource usage specifications during application running?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-background-tasks-6
fileName: faqs-background-tasks-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Background Tasks"
updated: "2026-05-15 01:46:48"
---
# What are the process resource usage specifications during application running?

The memory resource quota is 2 GB. When the memory usage exceeds 2 GB for one consecutive minute, an alarm is generated in the foreground and the process is ended in the background.

- If the average single-core usage is higher than 10% within 10 minutes, the process is ended.
- If the average single-core usage is higher than 7.5% within 20 minutes, the process is ended.
- If the average single-core usage is higher than 2.5% within 60 minutes, the process is ended.
- If the average single-core usage is higher than 1.3% within 120 minutes, the process is ended.
  I/O: The resource quota is 1 GB. The quota is reset after process restart.

**Reference**

[Stage Model Development Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/stage-model-development-overview)

[Background Tasks Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/background-tasks-api)
