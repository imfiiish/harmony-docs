---
title: "Can the NavDestination page in the Navigation component be cached so that it can be reused when pushed onto the stack next time?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-404
fileName: faqs-arkui-404
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# Can the NavDestination page in the Navigation component be cached so that it can be reused when pushed onto the stack next time?

**Symptom**

Does **NavDestination** support page caching? The page needs to be refreshed after pushStack.

**Solution**

**NavDestination** does not support page caching. The page is destroyed after being popped from the stack.
