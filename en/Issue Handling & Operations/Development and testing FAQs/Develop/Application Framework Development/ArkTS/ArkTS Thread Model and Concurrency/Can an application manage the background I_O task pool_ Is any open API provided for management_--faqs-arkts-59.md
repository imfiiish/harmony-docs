---
title: "Can an application manage the background I/O task pool? Is any open API provided for management?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-59
fileName: faqs-arkts-59
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:55"
---
# Can an application manage the background I/O task pool? Is any open API provided for management?

1. The number of background TaskPool threads is determined by the load and hardware and cannot be directly managed. You can use the serial queue and task group for task management.

2. The I/O task pool is scheduled at the bottom layer and cannot be managed by an application.
