---
title: "Can child component events be passed to parent components?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-180
fileName: faqs-arkui-180
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# Can child component events be passed to parent components?

Currently, ArkUI does not support direct event propagation chains. To achieve similar functionality, use @Link or @Provide and @Consume for state synchronization between parent and child components; combined with @Watch, changes to state variables can be passed between components.

**Reference**

[@Link Decorator: Implementing Two-Way Synchronization Between Parent and Child Components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link)

[@Provide and @Consume Decorators: Two-Way Synchronization with Descendant Components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume)

[@Watch Decorator: Getting Notified of State Variable Changes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch)
