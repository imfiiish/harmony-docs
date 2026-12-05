---
title: "How do I load SVGA files?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-392
fileName: faqs-arkui-392
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I load SVGA files?

**Question**

I need to use SVGA files to play pictures, motions, and animations on multiple pages in an application. How do I load SVGA animations in HarmonyOS?

**Answer**

Currently, there is no HarmonyOS native API available for loading SVGA files. You can load SVGA files as follows:

- Convert the SVGA files to formats supported by lottie and @tencent/libpag.
- Use the Web component to access an HTML5 page, and use the related player in the HTML5 page to load SVGA files.

You are advised to use **svga2lottie** or other conversion tools to convert the format.
