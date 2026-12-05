---
title: "What is the relationship between the onAreaChange and windowStatusChange callback events? Which one is triggered earlier?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-381
fileName: faqs-arkui-381
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# What is the relationship between the onAreaChange and windowStatusChange callback events? Which one is triggered earlier?

**onAreaChange** is a callback event of the component, which is called when the position, width, or height of the component layout changes. That is, the layout change may be triggered by non-window status factors such as parent container adjustment. **windowStatusChange** is a callback event of the window, which is called when the window status changes. That is, the window status change may be triggered by non-component layout factors such as system events. The two events describe different objects, and are not necessarily triggered in sequence. For example, resizing the window may trigger both **windowStatusChange** and the component's **onAreaChange** simultaneously. However, they are driven by different mechanisms — when the user resizes the window, the **windowStatusChange** event is usually triggered first, and then the component's **onAreaChange** event is triggered due to layout changes.
