---
title: "How do I implement modular code management and cross-module routing without using a UIAbility?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-27
fileName: faqs-package-structure-27
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:32"
---
# How do I implement modular code management and cross-module routing without using a UIAbility?

You can use HSPs for module management. HSPs support page-to-page routing without requiring manual package imports. To implement routing, use either of the following methods:

Method 1: For routing to pages within the HSP, use the following format: @bundle:bundleName/moduleName/path/pageFileName (without the .ets extension)

Method 2: For routing within the entry module, use the following format: pages/pageFileName (without the .ets extension)

- Routing to the HSP page: Please use method 1.
- Routing from the HSP to the entry page: Please use method 2.
- Routing between HSP pages: Please use method 1.

**Reference**

[HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp)
