---
title: "How do I customize event transfer between parent and child components to, for example, resolve scrolling conflicts?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-40
fileName: faqs-arkui-40
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:57"
---
# How do I customize event transfer between parent and child components to, for example, resolve scrolling conflicts?

1. When processing a touch event, the system conducts hit testing—from the parent component to its children—to determine the component that needs to respond to the event. Subsequent gesture recognition and competition are performed based on the hit testing result.

2. You can set the **hitTestBehavior** attribute to specify how a component behaves during hit testing.

3. You can achieve further intervention on gesture recognition and competition results with custom events and custom gesture judgment.

**Reference**

[Hit Test Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior), [Custom Event Dispatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-on-child-touch-test), [Custom Gesture Judgment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-customize-judge)
