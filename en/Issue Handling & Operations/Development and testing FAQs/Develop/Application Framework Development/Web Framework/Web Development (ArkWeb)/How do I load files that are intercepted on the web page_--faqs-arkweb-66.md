---
title: "How do I load files that are intercepted on the web page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-66
fileName: faqs-arkweb-66
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:59"
---
# How do I load files that are intercepted on the web page?

**Question**

When an image request is intercepted, the **response.setResponseData()** method is used to return the image file in the local sandbox. However, the **setResponseData** method supports only the **string | number** and **resource** parameters. How do I convert the image file in the sandbox to a resource object?

**Answer**

Currently, the [setResponseData](https://developer.huawei.com/consumer/en/doc/harmonyos-references/arkts-basic-components-web-webresourceresponse#setresponsedata9) method supports the ArrayBuffer type, including the image, font, audio, and video types.
