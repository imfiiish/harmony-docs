---
title: "How do I resolve the 'Cannot add xxxx items to index' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-131
fileName: faqs-compiling-and-building-131
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "Cannot add xxxx items to index" error?

**Symptom**

The error message "Cannot add xxxx items to index" is displayed during compilation.

**Possible Causes**

There is a function within the compiled file that contains a large number of object literals, array literals, and strings, causing the number of items to exceed the limit (65536).

**Solution**

Check the relevant files and split the functions that have the aforementioned causes.
