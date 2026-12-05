---
title: "Failed to Open a File Preview via the openPreview API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/preview-faq-1
fileName: preview-faq-1
lang: en
section: "Guides and API references > Guides > Application Services > Preview Kit > FAQs"
updated: "2026-12-02 11:48:34"
---
# Failed to Open a File Preview via the openPreview API

When the [openPreview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/preview-arkts#openpreview) API of Preview Kit passes the file preview information, only the [URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-uri-intro) of the file can be passed. The sandbox path of the file cannot be passed.

If the preview fails after the **openPreview** API is called, check whether the URI is passed and whether the URI exists.
