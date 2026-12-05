---
title: "In which lifecycle is it recommended to receive parameters on the Navigation page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-419
fileName: faqs-arkui-419
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# In which lifecycle is it recommended to receive parameters on the Navigation page?

- When a page is newly created, it is advised to process parameters in the onReady lifecycle of NavDestination.
- In API version 18 or earlier, you need to manage parameters manually in the single-instance redirection scenario.
- If both onReady and onNewParam are implemented, the onNewParam callback is preferentially triggered in API version 9 or later.
