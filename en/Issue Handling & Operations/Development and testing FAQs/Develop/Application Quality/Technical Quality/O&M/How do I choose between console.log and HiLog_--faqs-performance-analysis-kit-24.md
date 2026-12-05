---
title: "How do I choose between console.log and HiLog?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-24
fileName: faqs-performance-analysis-kit-24
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:52"
---
# How do I choose between console.log and HiLog?

- The console.log encapsulates the HiLog system with the default parameter configuration, in which the service domain is A0c0d0, the log tag is JSApp, and the log level is info.
- HiLog contains four parts: service domain, log tag, log level, and log content, which you can customize.
- The console is mainly used in the application development and debugging phase.
- You are advised to use HiLog, which classifies and processes logs in a unified manner. If you use console.log to print logs, it is inconvenient to locate logs.

**Reference**

[Hilog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hilog)
