---
title: "Device Types in Uploaded Package Inconsistent with Declared Device Types During Package Upload"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-4
fileName: scan-faq-4
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:41"
---
# Device Types in Uploaded Package Inconsistent with Declared Device Types During Package Upload

**Problem**

When I upload my app package to release my app, AppGallery Connect displays an error message indicating that the device types in the uploaded software package are inconsistent with the declared device types, and asks me to upload a correct software package or modify the declared device types.

**Solution**

1. Verify that **deviceTypes** settings in the **module.json5** file in the **entry** directory of your project are the same as the supported device types that you select in AppGallery Connect. For example, if mobile phone is selected as a supported device type, include phone in the settings of **deviceTypes** in the **module.json5** file.
2. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.
