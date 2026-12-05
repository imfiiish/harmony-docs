---
title: "What are the differences between the stage model and the FA model in intra-process object sharing?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-50
fileName: faqs-ability-50
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-11-20 03:44:06"
---
# What are the differences between the stage model and the FA model in intra-process object sharing?

- In the stage model, multiple application components share the same ArkTS engine instance. This allows application components to share objects and statuses, which reduces the memory usage of complex applications.
- In the FA model, each application component exclusively uses an ArkTS engine instance.

Therefore, you are advised to use the stage model when developing complex applications in distributed scenarios.

**Reference**

[Differences Between the FA Model and Stage Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/stage-model-development-overview)
