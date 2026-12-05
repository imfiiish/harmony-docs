---
title: "How do I print the char pointer in native code?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-47
fileName: faqs-ndk-47
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:00"
---
# How do I print the char pointer in native code?

You can print the char pointer after importing the HiLog library. When printing it, add {public}.

OH_LOG_INFO(LOG_APP, "%{public}s," path); // In this case, the char pointer can be printed.

OH_LOG_INFO(LOG_APP, "%s," path); // In this case, the char pointer cannot be printed.

Sample code:

```
char *path = "abc";
OH_LOG_INFO(LOG_APP, "path: %{public}s", path);
```
