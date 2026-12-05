---
title: "Is there a maximum number of pages limit for navigation? If the router stack exceeds 32, will it be unresponsive or will it throw an error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-260
fileName: faqs-arkui-260
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# Is there a maximum number of pages limit for navigation? If the router stack exceeds 32, will it be unresponsive or will it throw an error?

There is no maximum limit to the number of pages for navigation. However, it is limited by the system router stack during actual running. However, when the router stack exceeds 32 pages, the system will stop responding and no new pages will be pushed onto the stack.
