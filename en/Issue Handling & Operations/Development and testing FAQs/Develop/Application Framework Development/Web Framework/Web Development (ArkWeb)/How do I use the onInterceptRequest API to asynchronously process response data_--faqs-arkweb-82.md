---
title: "How do I use the onInterceptRequest API to asynchronously process response data?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-82
fileName: faqs-arkweb-82
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:47:02"
---
# How do I use the onInterceptRequest API to asynchronously process response data?

You can use [setResponseIsReady](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webresourceresponse#setresponseisready9) to set whether the resource response data is ready. For example, after data is asynchronously obtained, you need to call **setResponseIsReady(true)** to notify the system that the response data is ready. For details, see [onInterceptRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptrequest9).
