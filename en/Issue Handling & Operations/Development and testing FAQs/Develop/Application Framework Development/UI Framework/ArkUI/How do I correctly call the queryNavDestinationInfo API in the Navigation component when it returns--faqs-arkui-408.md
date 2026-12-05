---
title: "How do I correctly call the queryNavDestinationInfo API in the Navigation component when it returns undefined?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-408
fileName: faqs-arkui-408
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I correctly call the queryNavDestinationInfo API in the Navigation component when it returns undefined?

**queryNavDestinationInfo()** starts searching upward from the parent component of the current component, excluding sibling components, and returns upon finding the first **NavDestination**. If the query is performed in the custom component where NavDestination is located, **undefined** is returned.

For details, see [queryNavDestinationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-api#querynavdestinationinfo).
