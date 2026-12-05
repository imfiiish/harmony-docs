---
title: "What is the difference if I call on() before setSessionId() and after setSessionId()?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-27
fileName: faqs-local-database-management-27
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:55"
---
# What is the difference if I call on() before setSessionId() and after setSessionId()?

You should call **on()** and then **setSessionId()**. If you call **setSessionId()** and then **on()**, the data changes in this period cannot be obtained. The specific impact depends on the service logic and code.
