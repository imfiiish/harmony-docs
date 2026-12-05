---
title: "Why does it not trigger the onPop of B and C during Navigation page redirection from A->B->C->D, with D directly calling popToName to navigate to A?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-418
fileName: faqs-arkui-418
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# Why does it not trigger the onPop of B and C during Navigation page redirection from A->B->C->D, with D directly calling popToName to navigate to A?

**Symptom**

Will the **onPop** of B and C be triggered when pages go from A->B->C->D, and D directly calls **popToName** to navigate to A?

**Solution**

- onPop is triggered only when the pages are returned in the reverse order of push. For example, if pages go from A->B->C->D, the onPop callback is triggered only when pages go from D->C, C->B, or B->A. popToName returns across levels and skips the middle page stack without triggering the life cycle callback, which is different from the pop mechanism.
- Since API version 15, you are advised to use onResult to process route parameters in return scenarios.
