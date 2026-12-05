---
title: "How do I manage Navigation page parameters, for example, transferring parameters, returning parameters, and obtaining parameters?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-420
fileName: faqs-arkui-420
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-20 03:44:06"
---
# How do I manage Navigation page parameters, for example, transferring parameters, returning parameters, and obtaining parameters?

- Transferring parameters:
  1. Navigation route redirection APIs (Page Navigation related APIs: pushPath, pushPathByName, pushDestination, and pushDestinationByName) support parameter transfer. You can use the APIs to transfer parameters.
  2. Also, you can use AppStorage to manage parameters. For example, save parameters when navigating and instruct the target page to obtain the parameters.
- Receiving parameters - in the push scenario:
  1. When a page is newly created, it is advised to process parameters in the onReady lifecycle of NavDestination.
  2. In API version 18 or earlier, you need to manage parameters manually in the single-instance redirection scenario. For example, you can use appStorage to save and obtain route parameters.
  3. Since API 19, you can process single-instance redirection parameters in the onNewParam callback of NavDestination.
- In the pop return scenario:
  1. Since API version 15, you are advised to use onResult to process route parameters in return scenarios.
