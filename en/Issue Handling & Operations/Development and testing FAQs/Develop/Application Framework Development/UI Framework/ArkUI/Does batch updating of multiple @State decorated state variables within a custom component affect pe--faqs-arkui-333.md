---
title: "Does batch updating of multiple @State decorated state variables within a custom component affect performance?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-333
fileName: faqs-arkui-333
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# Does batch updating of multiple @State decorated state variables within a custom component affect performance?

**Question**

In a custom component, there are 20 @State decorated variables, and each @State variable supports value update. During batch modification, the update APIs of each state are called. Batch update operations may cause frequent component refreshes, and the impact on performance needs to be evaluated.

**Answer**

Updating multiple state variables simultaneously will not cause performance issues because each @State has the capability to update the UI, and batch modification will not cause a component to be redrawn multiple times. The framework merges UI update requests when the state changes and processes them at the same time when the **Vsync** signal arrives. Therefore, regardless of the number of @State variables modified, only one refresh is triggered.
