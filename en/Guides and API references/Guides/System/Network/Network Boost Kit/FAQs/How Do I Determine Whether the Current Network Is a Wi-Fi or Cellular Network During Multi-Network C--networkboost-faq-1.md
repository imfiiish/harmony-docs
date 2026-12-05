---
title: "How Do I Determine Whether the Current Network Is a Wi-Fi or Cellular Network During Multi-Network Concurrent Transmission?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-faq-1
fileName: networkboost-faq-1
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > FAQs"
updated: "2026-12-02 11:52:58"
---
# How Do I Determine Whether the Current Network Is a Wi-Fi or Cellular Network During Multi-Network Concurrent Transmission?

After the request for multi-network concurrency succeeds, multiple available netHandles can be obtained. Query the network information using the [connection.getNetCapabilities()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#connectiongetnetcapabilities) method and determine the network type based on the [NetBearType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#netbeartype) field. **BEARER_CELLULAR** indicates a cellular network, and **BEARER_WIFI** indicates a Wi-Fi network. When designing the multi-network concurrency policy, you can adjust the network tasks of the corresponding network path based on the network type and network capability.
