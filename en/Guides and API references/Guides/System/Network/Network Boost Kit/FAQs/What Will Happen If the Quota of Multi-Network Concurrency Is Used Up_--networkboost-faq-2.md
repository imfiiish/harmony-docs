---
title: "What Will Happen If the Quota of Multi-Network Concurrency Is Used Up?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-faq-2
fileName: networkboost-faq-2
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > FAQs"
updated: "2026-12-02 11:53:06"
---
# What Will Happen If the Quota of Multi-Network Concurrency Is Used Up?

If the quota (number of sessions or duration) is used up, the usage is restricted and multi-network concurrency is automatically released. Your app can listen to the exit callback in [netHandover.on('multiPathStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/networkboost-nethandover#nethandoveronmultipathstatechange). If the multi-network concurrency capability is requested again, an error code will be thrown. Your app can determine the error type by checking the error code in [netHandover.requestMultiPath()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/networkboost-nethandover#nethandoverrequestmultipath). The quota information is updated every 24 hours.
