---
title: "Will performance be compromised by inter-thread communication of JS objects that depends on serialization?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-24
fileName: faqs-arkts-24
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:48"
---
# Will performance be compromised by inter-thread communication of JS objects that depends on serialization?

Inter-thread communication relies on serialization and deserialization, with the required time proportional to the data volume. To optimize performance, control the amount of data transmitted or use an ArrayBuffer or SharedArrayBuffer for transfer and sharing.
