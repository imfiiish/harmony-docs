---
title: "What should I do if the onKeyEvent event of the Web component is not triggered as expected?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-3
fileName: faqs-arkweb-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:47"
---
# What should I do if the onKeyEvent event of the Web component is not triggered as expected?

**Symptom**

The **onKeyEvent** event is set for the **Web** component to listen for keyboard events. However, it is not triggered when a key is pressed or released.

**Solution**

Currently, the **Web** component does not support the **onKeyEvent** event. To listen for keyboard events for the **Web** component, you can use the **onInterceptKeyEvent** callback.

**Reference**

[onInterceptKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptkeyevent9)
