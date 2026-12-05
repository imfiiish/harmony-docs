---
title: "What should I do if error 2300023 is reported when a file larger than 5 MB is sent via an HTTP request?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-64
fileName: faqs-network-64
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:47:01"
---
# What should I do if error 2300023 is reported when a file larger than 5 MB is sent via an HTTP request?

By default, a maximum of 5 MB of data can be transferred via an HTTP request (this default specification is extended to 50 MB since API version 23). When the data size exceeds 5 MB, you can set **maxLimit** in [HttpRequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http#httprequestoptions) to increase the maximum data size to 100 MB. If the file size exceeds 100 MB or if the file size is uncertain but may exceed 100 MB, you are advised to use [requestInStream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http#requestinstream10) to initiate a streaming request. For details, see [Initiating an HTTP Streaming Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/http-request#initiating-an-http-streaming-request).
