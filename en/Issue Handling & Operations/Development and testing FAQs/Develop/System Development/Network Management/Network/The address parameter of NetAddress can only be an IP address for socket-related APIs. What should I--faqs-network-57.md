---
title: "The address parameter of NetAddress can only be an IP address for socket-related APIs. What should I do if only the host is available?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-57
fileName: faqs-network-57
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:47:00"
---
# The address parameter of NetAddress can only be an IP address for socket-related APIs. What should I do if only the host is available?

Use **getAddressByName** to resolve the host name to obtain the IP address.

**Reference**

[getAddressByName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#getaddressbyname)
