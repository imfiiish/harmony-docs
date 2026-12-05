---
title: "How do I set XComponent to transparent?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-139
fileName: faqs-arkui-139
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I set XComponent to transparent?

Set the related universal attributes for the **XComponent** to achieve the purpose. Note that the background, opacity, and image effect attributes are partially supported depending on the type. When the type is **TEXTURE**, the background color, opacity, and shadow (of image effects) attributes are supported. For configuration of other attributes, you are advised to use the APIs provided by EGL/OpenGL ES instead.

**Reference**

[XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent), [Background](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background), [Opacity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-opacity), [Image Effects](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect)
