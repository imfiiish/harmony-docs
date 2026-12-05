---
title: "Why does the color: 'rgba(0, 0, 255, .5)' settings fail to take effect?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-123
fileName: faqs-arkui-123
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:04"
---
# Why does the color: 'rgba(0, 0, 255, .5)' settings fail to take effect?

For color values in the RGBA format, the leading zeros must not be omitted. Change **rgba(0, 0, 255, .5)** to **rgba(0, 0, 255, 0.5)** for the settings to take effect.

**Reference**

[ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor)
