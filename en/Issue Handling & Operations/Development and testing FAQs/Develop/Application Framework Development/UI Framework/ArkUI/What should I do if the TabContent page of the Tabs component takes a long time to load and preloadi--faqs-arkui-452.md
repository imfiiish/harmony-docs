---
title: "What should I do if the TabContent page of the Tabs component takes a long time to load and preloading is not working?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-452
fileName: faqs-arkui-452
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if the TabContent page of the Tabs component takes a long time to load and preloading is not working?

**Possible Causes**

When [aboutToAppear()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear) is called, the **Tabs** component has not been rendered. As a result, the **preloadItems** method preloads an index that does not exist.

**Solution**

The [onWillShow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#onwillshow12) method in **TabContent** can implement preloading. However, the **onWillShow()** callback is triggered each time the **Tabs** is switched, which requires throttling.
