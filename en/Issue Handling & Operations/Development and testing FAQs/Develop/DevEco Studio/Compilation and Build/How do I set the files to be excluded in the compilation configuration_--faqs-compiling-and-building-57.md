---
title: "How do I set the files to be excluded in the compilation configuration?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-57
fileName: faqs-compiling-and-building-57
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:37"
---
# How do I set the files to be excluded in the compilation configuration?

Perform the following configuration in the module-level **build-profile.json5** file:

```
"nativeLib": {
  "debugSymbol": {
    "strip": true,
    "exclude": [
      "**/3.so"
    ]
  }
},
```
