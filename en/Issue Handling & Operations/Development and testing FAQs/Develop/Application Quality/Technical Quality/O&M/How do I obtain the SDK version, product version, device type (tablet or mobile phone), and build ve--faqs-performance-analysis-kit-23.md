---
title: "How do I obtain the SDK version, product version, device type (tablet or mobile phone), and build version of a device?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-23
fileName: faqs-performance-analysis-kit-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:52"
---
# How do I obtain the SDK version, product version, device type (tablet or mobile phone), and build version of a device?

Use the **deviceInfo** module of **@kit.BasicServicesKit** to obtain the information about the device where the application is located.

- deviceInfo.sdkApiVersion: indicates the SDK version.
- deviceInfo.displayVersion: indicates the product version.
- deviceInfo.deviceType: indicates the device type (tablet or mobile phone).
- deviceInfo.buildVersion: indicates the build version.

For details, see [@ohos.deviceInfo (Device Information)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info).
