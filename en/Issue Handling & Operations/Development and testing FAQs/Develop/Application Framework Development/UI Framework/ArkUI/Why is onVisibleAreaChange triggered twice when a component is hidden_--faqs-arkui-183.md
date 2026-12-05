---
title: "Why is onVisibleAreaChange triggered twice when a component is hidden?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-183
fileName: faqs-arkui-183
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# Why is onVisibleAreaChange triggered twice when a component is hidden?

**Symptom**

With **ratios** set to **[0, 1]**, a component's disappearance triggers the **onVisibleAreaChange** event twice.

**Solution**

To trigger the event only once, set only one ratio.
