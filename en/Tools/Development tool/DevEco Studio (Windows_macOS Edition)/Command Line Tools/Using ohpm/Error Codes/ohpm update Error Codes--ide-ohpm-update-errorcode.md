---
title: "ohpm update Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-update-errorcode
fileName: ide-ohpm-update-errorcode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Error Codes"
updated: "2026-12-03 06:51:34"
---
# ohpm update Error Codes

#### 00606001 Version Number Included in ohpm update

**Error Message**

Has Version.

**Symptom**

The version number is included in the **ohpm update** command.

**Possible Causes**

A version number is appended to the **ohpm update library** command, for example, **ohpm update library@2.0.0**.

**Solution**

Specify only the package name for the **ohpm update** command, for example, **ohpm update library**. No version number should be included.

#### 00606002 Non-Standard Regex Used in ohpm update --tag-filter

**Error Message**

Tag Filter Non Standard Regex.

**Symptom**

A non-standard regex is used in the **ohpm update --tag-filter*<regex>** command.

**Possible Causes**

A non-standard regex is used in the **ohpm update --tag-filter *<regex>** command. For example, **ohpm update library --tag-filter [a-z**, where **[a-z** is an invalid regex. The correct regex is **[a-z]**.

**Solution**

Check and modify the regex to comply with standard regular expression syntax.
