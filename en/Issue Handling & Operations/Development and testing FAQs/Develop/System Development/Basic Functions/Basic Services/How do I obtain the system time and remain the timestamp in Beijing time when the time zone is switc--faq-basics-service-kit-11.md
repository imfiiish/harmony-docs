---
title: "How do I obtain the system time and remain the timestamp in Beijing time when the time zone is switched?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faq-basics-service-kit-11
fileName: faq-basics-service-kit-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Basic Functions > Basic Services"
updated: "2026-05-15 01:46:50"
---
# How do I obtain the system time and remain the timestamp in Beijing time when the time zone is switched?

Use [systemDateTime.getTime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegettime10) to obtain the time elapsed since the Unix epoch. The **getTime** method obtains the Unix timestamp, which is irrelevant to the time zone. Therefore, the return timestamp is the same regardless of the time zone.
