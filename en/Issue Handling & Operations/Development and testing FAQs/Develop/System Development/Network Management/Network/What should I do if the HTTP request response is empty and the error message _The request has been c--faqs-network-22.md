---
title: "What should I do if the HTTP request response is empty and the error message 'The request has been canceled or the number of requests exceeds 100' is reported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-22
fileName: faqs-network-22
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:53"
---
# What should I do if the HTTP request response is empty and the error message "The request has been canceled or the number of requests exceeds 100" is reported?

The error message indicates that the **httpRequest** object does not exist. The possible cause is that the number of HTTP requests has reached the maximum value (100), or the **destroy** method has been called to delete the **httpRequest** object.
