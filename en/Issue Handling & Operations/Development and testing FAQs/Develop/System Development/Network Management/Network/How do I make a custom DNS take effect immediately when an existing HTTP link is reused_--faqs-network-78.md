---
title: "How do I make a custom DNS take effect immediately when an existing HTTP link is reused?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-78
fileName: faqs-network-78
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:47:02"
---
# How do I make a custom DNS take effect immediately when an existing HTTP link is reused?

The default timeout interval of the local DNS cache is 10 minutes. For HTTP 1.1, you can initiate a request with the timeout interval of 1 ms. When the request times out, the reused TCP flow ends. If a request is initiated again, the custom DNS rule is used.
