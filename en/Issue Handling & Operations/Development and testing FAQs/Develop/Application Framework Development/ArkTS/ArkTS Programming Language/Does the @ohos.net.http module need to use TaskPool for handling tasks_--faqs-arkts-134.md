---
title: "Does the @ohos.net.http module need to use TaskPool for handling tasks?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-134
fileName: faqs-arkts-134
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# Does the @ohos.net.http module need to use TaskPool for handling tasks?

The decision depends on the service scenario and implementation requirements. If the number of network requests is small or the subsequent data processing takes a short time, leveraging TaskPool is unnecessary, as it would introduce overhead from thread management and data transfer. However, if there are a large number of network requests and it takes a long time to process the data obtained, leveraging TaskPool can help manage these tasks more efficiently and reduce the workload on the UI main thread.
