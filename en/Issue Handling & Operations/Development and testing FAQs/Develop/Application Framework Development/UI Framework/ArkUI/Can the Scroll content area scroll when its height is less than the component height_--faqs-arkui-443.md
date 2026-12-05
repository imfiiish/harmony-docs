---
title: "Can the Scroll content area scroll when its height is less than the component height?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-443
fileName: faqs-arkui-443
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# Can the Scroll content area scroll when its height is less than the component height?

You can set the scroll direction of the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component using the [scrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollable) API. By default, **alwaysEnabled** is set to **false**. If the content size is not greater than the container size, the content cannot be scrolled. If the scroll direction is set to **Vertical**, the scroll content area can scroll only when it is higher than the **Scroll** component height. If the scroll direction is set to **Horizontal**, the scroll content area can scroll only when it is wider than the **Scroll** component width. In addition, if the **alwaysEnabled** attribute of [EdgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#edgeeffect) of the **Scroll** component is set to **true**, the scroll content area can scroll even if it is smaller than the **Scroll** component size.

**Reference**

[EdgeEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#edgeeffectoptions11)

[Sample Code for Setting alwaysEnabled to true](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#example-8-setting-the-single-side-edge-effect)
