---
title: "How do I determine whether an application can be uninstalled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-14
fileName: faqs-package-structure-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:26"
---
# How do I determine whether an application can be uninstalled?

1. Call the bundleManager.getApplicationInfo API to obtain application information.
2. Check the removable property in the obtained information to find out whether the application can be uninstalled.

**Reference**

[ApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo)
