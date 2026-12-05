---
title: "What should I do if the Image or ImageSpan component would not load an image when a string-type path is passed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-153
fileName: faqs-arkui-153
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# What should I do if the Image or ImageSpan component would not load an image when a string-type path is passed?

Currently, only constants are supported, so you need to extract the string and wrap it with **$r()**. The code snippet is as follows:

```
localImageName = $r( 'app.media.icon' )
```
