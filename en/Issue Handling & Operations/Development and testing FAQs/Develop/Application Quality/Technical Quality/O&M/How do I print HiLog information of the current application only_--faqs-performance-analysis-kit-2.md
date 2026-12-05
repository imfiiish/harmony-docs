---
title: "How do I print HiLog information of the current application only?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-2
fileName: faqs-performance-analysis-kit-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:47"
---
# How do I print HiLog information of the current application only?

Use the HiLog command line tool to filter the logs of the current application.

```
hilog -T xxx filters logs by tag.
hilog –D xxx filters logs by domain.
hilog -e matches the log information with regular expressions and filters logs by tag, domain, and pid. Multi-layered filtering, combination filtering, and reverse filtering are supported.
```
