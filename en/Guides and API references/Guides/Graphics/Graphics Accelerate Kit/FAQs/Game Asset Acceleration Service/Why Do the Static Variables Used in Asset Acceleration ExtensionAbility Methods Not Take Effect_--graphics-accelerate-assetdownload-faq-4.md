---
title: "Why Do the Static Variables Used in Asset Acceleration ExtensionAbility Methods Not Take Effect?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-4
fileName: graphics-accelerate-assetdownload-faq-4
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Asset Acceleration Service"
updated: "2026-12-02 11:47:18"
---
# Why Do the Static Variables Used in Asset Acceleration ExtensionAbility Methods Not Take Effect?

The process of the asset acceleration ExtensionAbility might switch during its operation. Avoid using the app's own context variables, such as class member variables and global static variables, inside the ExtensionAbility methods.

To share variables in different asset acceleration **ExtensionAbility** methods, use the [data persistence technique](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-data-persistence-overview).
