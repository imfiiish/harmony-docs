---
title: "What does netId mean in the netHandle object returned by connection.getDefaultNet?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-5
fileName: faqs-network-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:49"
---
# What does netId mean in the netHandle object returned by connection.getDefaultNet?

**Question**

What does netId mean in the netHandle object returned by connection.getDefaultNet?

**Answer**

In normal cases, the value **0** of **netId** in **netHandle** indicates that the network is not connected, and a value greater than or equal to **100** indicates that the network is connected.

**Reference**

[NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#nethandle)
