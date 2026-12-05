---
title: "How do I remove the Video component from a page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-187
fileName: faqs-arkui-187
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I remove the Video component from a page?

**Symptom**

When **ForEach** is used to refresh the UI, the **Video** component in the array is removed, while the previous **Video** component still occupies the screen.

**Solution**

You can call the [exitFullscreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#exitfullscreen) method to exit full-screen playing before removing the **Video** component. Only in this way can the **Video** component be removed.

**Reference**

[Video](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-media-components-video)
