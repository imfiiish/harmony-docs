---
title: "How do I view stack traces for error logs generated in ArkCompiler?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-29
fileName: faqs-performance-analysis-kit-29
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:53"
---
# How do I view stack traces for error logs generated in ArkCompiler?

To view stack traces for exceptions thrown during native code execution, run the following commands:

Enable backtrace:

```
hdc shell param set persist.ark.properties 0x125c 
hdc shell reboot
```

Restore defaults:

```
hdc shell param set persist.ark.properties 0x105c 
hdc shell reboot
```
