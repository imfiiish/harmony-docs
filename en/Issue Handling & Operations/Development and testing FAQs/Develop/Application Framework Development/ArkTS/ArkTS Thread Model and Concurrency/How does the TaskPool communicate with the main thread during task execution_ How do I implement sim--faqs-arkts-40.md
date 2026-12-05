---
title: "How does the TaskPool communicate with the main thread during task execution? How do I implement simultaneous access to the same memory variable?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-40
fileName: faqs-arkts-40
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:53"
---
# How does the TaskPool communicate with the main thread during task execution? How do I implement simultaneous access to the same memory variable?

Tasks in the TaskPool can trigger the **onReceiveData** callback of the main thread through **sendData**. However, communication from the main thread to child threads is not supported yet.

Multiple threads can operate the same memory by using SharedArrayBuffer.
