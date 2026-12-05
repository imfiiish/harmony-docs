---
title: "Does the Tabs component support lazy loading?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-431
fileName: faqs-arkui-431
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# Does the Tabs component support lazy loading?

If the SDK version is API 18 or earlier, the **Tabs** component does not support lazy loading. You can implement page lazy loading and resource release by using a custom **TabBar** with the **Swiper** component and **LazyForEach**. For details, see [Implementing Lazy Loading and Resource Release of Pages](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-13-implementing-lazy-loading-and-resource-release-of-pages).

Since API version 19, the [cachedMaxCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#cachedmaxcount19) attribute is added to the Tabs component to set the maximum number of child components to cache and the caching mode. Child components outside the caching range will be released. For details, see [Releasing the Tabs Child components](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-18-releasing-the-tabs-child-components).
