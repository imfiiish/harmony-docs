---
title: "What should I do if an error is reported during Navigation inter-module redirection?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-423
fileName: faqs-arkui-423
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# What should I do if an error is reported during Navigation inter-module redirection?

**Question**

An error is reported when Navigation is routed to a submodule, and cross-package redirection fails. How do I locate and analyze the fault?

**Solution**

1. Configure the route table correctly by referring to the route table configuration process.
2. Pages in the route table need to be encapsulated using the NavDestination component because the Navigation framework requires that target pages must be inherited from the NavDestination class to be correctly routed.
3. Only HAR/HSP modules support cross-package redirection. You can check whether the type is har or shared via the module.json5 file.
