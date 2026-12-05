---
title: "What does error code 6 mean in the response to an HTTP request?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-3
fileName: faqs-network-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:48"
---
# What does error code 6 mean in the response to an HTTP request?

Error code 6 indicates that the host name cannot be resolved. Ping the URL in the request, and check whether the ping is successful.

The HTTP error code mapping is in the format of 2300000 + Curl error code. For more common error codes, see [libcurl Error Codes](https://curl.se/libcurl/c/libcurl-errors.html).

**Reference**

[Response Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http#request-1)
