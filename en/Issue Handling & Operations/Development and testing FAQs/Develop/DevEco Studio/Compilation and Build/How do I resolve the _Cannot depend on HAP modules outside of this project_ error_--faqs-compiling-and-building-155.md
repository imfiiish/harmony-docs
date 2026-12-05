---
title: "How do I resolve the 'Cannot depend on HAP modules outside of this project' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-155
fileName: faqs-compiling-and-building-155
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "Cannot depend on HAP modules outside of this project" error?

**Symptom**

The "Cannot depend on HAP modules outside of this project" error is reported during compilation.

**Possible Causes**

In the **build-profile.json5** file located in the project root directory, the value of the **srcPath** field contains a reference to a HAP module outside of the current project.

**Solution**

Replace any references to HAP modules outside of the current project with references to HSP or HAR modules.
