---
title: "Are there any callback events after a component refresh in ArkUI?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-209
fileName: faqs-arkui-209
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-11 07:46:01"
---
# Are there any callback events after a component refresh in ArkUI?

In ArkUI, there are callback events after a component refresh.

1. If it is an attribute refresh of the component, the attribute can be stored in a state variable, and changes in the state variable can be listened for with @Watch.

2. If it is a change in the size of the component, the change in the component area can be listened for through **onSizeChange()**.

**Reference**

[State Variable Change Listening](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch)
