---
title: "How do I implement exposure tracking in a scrollable container component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-7
fileName: faqs-arkui-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:50"
---
# How do I implement exposure tracking in a scrollable container component?

- To listen for the visible area change event, use the onVisibleAreaChange event.
- In the Scroll component, the onScrollStop event is triggered when the scrolling stops, allowing you to obtain the scrolling status of the component.
- To listen for the component area change event, use the onAreaChange event.
