---
title: "How do I resolve the 'Could not resolve 'xxx' from' error when the 'xxx' directory exists?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-120
fileName: faqs-compiling-and-building-120
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:40"
---
# How do I resolve the "Could not resolve 'xxx' from" error when the 'xxx' directory exists?

**Symptom**

The error message "Could not resolve '*xxx*' from" is displayed during compilation, even though the *xxx* directory is present and contains an **Index** file.

**Possible Causes**

When referencing a directory, the compiler automatically concatenates a lowercase **index** file, but the directory contains an uppercase **Index** file. During compilation in a case-sensitive environment, the **index** file cannot be found, resulting in an error.

**Solution**

When referencing a directory, explicitly specify the reference to the **Index** file in the directory, for example, **xxx/Index**.
