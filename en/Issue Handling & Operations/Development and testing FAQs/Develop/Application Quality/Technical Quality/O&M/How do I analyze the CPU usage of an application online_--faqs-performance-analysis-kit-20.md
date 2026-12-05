---
title: "How do I analyze the CPU usage of an application online?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-20
fileName: faqs-performance-analysis-kit-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:51"
---
# How do I analyze the CPU usage of an application online?

When a freeze event or frame loss occurs in an application, or the running status of an application needs to be evaluated, you can use the **HiDebug** API to obtain resource data and check the running status of the current application.

[@ohos.hidebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug) is a module that allows you to obtain the memory usage of an application, including the static heap memory (native heap) and proportional set size (PSS) occupied by the application process. It also allows you to export VM memory slices and collect VM CPU profiling data.
