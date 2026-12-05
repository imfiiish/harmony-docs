---
title: "Preview Fails When the URI Obtained by DocumentViewPicker Is Opened Through the openPreview API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/preview-faq-2
fileName: preview-faq-2
lang: en
section: "Guides and API references > Guides > Application Services > Preview Kit > FAQs"
updated: "2026-12-02 11:48:45"
---
# Preview Fails When the URI Obtained by DocumentViewPicker Is Opened Through the openPreview API

The file URI obtained by **DocumentViewPicker** has only the temporary permission. This permission cannot be used for preview. As a result, the preview fails. You can grant the [permanent permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-persistpermission) on the URI and then open the file using the openPreview API. Alternatively, you can copy the file to the app sandbox and preview the file in the sandbox.
