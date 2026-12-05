---
title: "What are the differences in usage between the WaterFlow, Grid, and List containers?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-324
fileName: faqs-arkui-324
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# What are the differences in usage between the WaterFlow, Grid, and List containers?

[WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) is suitable for multi-column waterfall layouts with unfixed heights.

[Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) is suitable for grid layouts. Though a similar grid layout effect can be achieved using the [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) attribute of [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), the **Grid** component provides better support for item dragging.

**List** is suitable for scenarios where the same column width is required, and content needs to be presented in a continuous, multi-line list layout.

| Feature | Grid | List lanes |
| --- | --- | --- |
| Dragging | Supported | Not supported |
| Layout optimization | Auto-snap | Manual calculation |
