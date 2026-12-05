---
title: "Why are HTTP requests still cached in the local DNS after custom DNS is configured?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-77
fileName: faqs-network-77
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:47:02"
---
# Why are HTTP requests still cached in the local DNS after custom DNS is configured?

Connection multiplexing is used for HTTP requests, which is based on domain name matching. If a connection that points to the same domain name can be reused, the existing connection will be reused. As a result, the custom rule does not take effect.
