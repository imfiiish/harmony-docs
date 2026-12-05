---
title: "What is the level of the context obtained by calling the createModuleContext API in the HAP?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-25
fileName: faqs-package-structure-25
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:32"
---
# What is the level of the context obtained by calling the createModuleContext API in the HAP?

1. The createModuleContext API obtains a base class context, which is used to obtain a context based on different module names, each pointing to a different HSP.
2. An HSP is merely a dynamic shared package that contains static resources, but it does not have the concept of context itself. Therefore, a context must be created to access these resources or module information.
3. The createModuleContext API obtains a module-level context, not an application context.

**Reference**

[Context (Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage)
