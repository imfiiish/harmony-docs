---
title: "How do I resolve the 'The name of the 'xxx' module must be a string, but received a value of type 'xxx'.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-151
fileName: faqs-compiling-and-building-151
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "The name of the 'xxx' module must be a string, but received a value of type 'xxx'." error?

**Symptom**

The "The name of the 'xxx' module must be a string, but received a value of type 'xxx'." error is reported during compilation.

**Possible Causes**

The module name configured in the **oh-package.json5** file of the module is not a string.

**Solution**

Open the **oh-package.json5** file located in the module directory and change the value of **name** to a string.
