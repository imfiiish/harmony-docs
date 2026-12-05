---
title: "How do I disable the default bottom sliding animation triggered by the removeByName method of the Navigation component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-438
fileName: faqs-arkui-438
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I disable the default bottom sliding animation triggered by the **removeByName** method of the **Navigation** component?

You can set [disableAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#disableanimation11) of **NavPathStack** to **true** to disable the route transition animations. **disableAnimation** also controls the animation switch for route operations such as **removeByName**. The sample code is as follows:

```
this.pageStack.disableAnimation(true);
```
