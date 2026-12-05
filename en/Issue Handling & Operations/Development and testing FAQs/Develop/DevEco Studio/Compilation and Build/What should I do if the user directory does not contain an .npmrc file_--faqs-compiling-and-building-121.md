---
title: "What should I do if the user directory does not contain an .npmrc file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-121
fileName: faqs-compiling-and-building-121
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:40"
---
# What should I do if the user directory does not contain an .npmrc file?

**Symptom**

During an attempt to create a project, the error message "Error: The hvigor depends on the npmrc file. Configure the npmrc file first." is displayed.

**Possible Causes**

The user directory does not contain an .npmrc file.

**Solution**

Create an .npmrc file in your user directory and configure the following information:

```
registry=https://repo.huaweicloud.com/repository/npm/
@ohos:registry=https://repo.harmonyos.com/npm/
```
