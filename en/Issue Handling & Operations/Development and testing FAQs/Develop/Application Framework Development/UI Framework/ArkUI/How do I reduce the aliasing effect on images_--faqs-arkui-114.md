---
title: "How do I reduce the aliasing effect on images?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-114
fileName: faqs-arkui-114
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:04"
---
# How do I reduce the aliasing effect on images?

**Solution**

Aliasing may occur when **ImageInterpolation.None** is set for the **Image** component. Therefore, you can set **interpolation** to **High**, **Medium**, or **Low** to reduce aliasing.

**Reference**

[ImageInterpolation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#imageinterpolation)
