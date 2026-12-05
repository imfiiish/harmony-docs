---
title: "Why is the length returned by fileIo.write is inconsistent with the content length?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-39
fileName: faqs-local-file-manager-39
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:58"
---
# Why is the length returned by fileIo.write is inconsistent with the content length?

The length returned by **fileIo.write()** is the length of the data actually written, in bytes. **String.length** returns the length of a string. The two values are in different units. **String.length** returns the number of UTF-16 encoding units. When a string contains non-ASCII characters, its byte length may exceed this value (for example, a Chinese character typically occupies 3 bytes).

Reference: **fileIo.write**
