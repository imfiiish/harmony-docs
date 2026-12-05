---
title: "Will the underlying system disable the socket connection if the network is unstable?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-33
fileName: faqs-network-33
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:55"
---
# Will the underlying system disable the socket connection if the network is unstable?

**Symptom**

Will the underlying system disable the socket connection if the network is unstable?

**Solution**

When the network is unstable (specifically, the network encounters intermittent disconnections), the underlying system will disconnect the socket connection and close the socket port without waiting for a timeout response.
