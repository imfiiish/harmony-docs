---
title: "How do I set nestedScroll so that the Scroll component scrolls first, and the outer scrolling container scrolls after the Scroll component scrolls to the edge?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-444
fileName: faqs-arkui-444
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I set nestedScroll so that the Scroll component scrolls first, and the outer scrolling container scrolls after the Scroll component scrolls to the edge?

**Question**

The **Scroll** component is nested in an outer scroll container. How do I set the nestedScroll to implement that the Scroll component scrolls first and then the outer scroll container after reaching the top or bottom?

**Solution**

You can use the following configuration solution:

**nestedScroll** attribute to the [NestedScrollMode.SELF_FIRST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#nestedscrollmode10) type to achieve this effect.

**NestedScrollMode.SELF_FIRST** indicates that the scroll component scrolls first, and then the parent component scrolls when the edge is reached.

**Reference**

[Using the nestedScroll Attribute](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-nested-scrolling#using-the-nestedscroll-attribute)
