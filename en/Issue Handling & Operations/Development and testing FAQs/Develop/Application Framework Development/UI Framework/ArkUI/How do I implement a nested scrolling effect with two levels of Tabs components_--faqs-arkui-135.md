---
title: "How do I implement a nested scrolling effect with two levels of Tabs components?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-135
fileName: faqs-arkui-135
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:04"
---
# How do I implement a nested scrolling effect with two levels of Tabs components?

**Symptom**

When a **Tabs** component is nested within another **Tabs**, swiping on the first or last page of the second-level **Tabs** component does not switch the tabs on the first-level **Tabs** component.

1. Disable boundary swiping of the second-level **Tabs** component.

2. Handle the logic for switching tabs in the first-level **Tabs** component when the second-level **Tabs** component reaches its boundary.

**Solution**

Set the **exposeInnerGesture** parameter to **true** to enable the first-level **Tabs** container to intercept the swipe gestures of a nested second-level **Tabs** container, thereby triggering the swipe gestures of the built-in **Swiper** component of first-level **Tabs** container.

You can define variables to record the index of the inner **Tabs** container and use this index to determine when to trigger the callback to block the swipe gestures of the outer **Tabs** container when the inner **Tabs** container reaches its boundaries.

For details, see [Example 2: Blocking Inner Container Gestures in Nested Scrolling](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#example-2-blocking-inner-container-gestures-in-nested-scrolling).
