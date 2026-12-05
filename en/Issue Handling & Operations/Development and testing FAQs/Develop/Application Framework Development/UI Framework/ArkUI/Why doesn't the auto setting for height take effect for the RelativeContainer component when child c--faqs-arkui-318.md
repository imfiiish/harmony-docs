---
title: "Why doesn't the auto setting for height take effect for the RelativeContainer component when child components use the container as an anchor?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-318
fileName: faqs-arkui-318
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# Why doesn't the auto setting for height take effect for the RelativeContainer component when child components use the container as an anchor?

Since the layout of child components requires determining the container height, while the container height depends on the result of the child component layout, this forms a circular dependency and thus a second layout is required. Because at this time, the layout of the child components is in the vertical direction relative to the container, while the layout of the parent component needs to depend on the result after the child components are laid out to perform layout again.

**Reference**

[Example 3: Configuring the Container to Adapt Its Size to Content](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-relativecontainer#example-3-configuring-the-container-to-adapt-its-size-to-content)
