---
title: "What are the common component attributes for which auto can be set?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-335
fileName: faqs-arkui-335
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# What are the common component attributes for which auto can be set?

- For the Row, Column, and RelativeContainer components, the auto option of width and height means to adapt to their child components.
- For the TextInput component, the auto option of width means to adapt to the text width. Unlike the layout component, the auto width of the TextInput component is adjusted only based on the input text content and is not affected by child components.
- For the flexBasis attribute, the auto option means that the base size of the component in the container along the main axis is the original size of the component.
