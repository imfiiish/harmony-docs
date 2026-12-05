---
title: "ohpm cache clean Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-cache-errorcode
fileName: ide-ohpm-cache-errorcode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Error Codes"
updated: "2026-12-03 06:51:35"
---
# ohpm cache clean Error Codes

#### 00601001 Empty Cache Subcommand

**Error Message**

Cache Subcommand Is Empty.

**Symptom**

The cache subcommand is empty.

**Possible Causes**

The cache subcommand is missing or incorrect.

**Solution**

Check the subcommand format and ensure it is correct, for example, **ohpm cache clean**.

#### 00601002 Unsupported Cache Subcommand

**Error Message**

Cache Subcommand Not Support.

**Symptom**

The cache subcommand is not supported.

**Possible Causes**

The cache subcommand is not supported.

**Solution**

Check the list of supported cache subcommands by running **ohpm cache -h**, then use a valid subcommand (such as **clean**).

#### 00601003 Invalid Cache Package

**Error Message**

Invalid Cache Package.

**Symptom**

The cache package is invalid.

**Possible Causes**

- The cache package has been modified, resulting in corruption or incompleteness.
- Network issues cause the package downloaded from the repository to fail local verification.

**Solution**

1. Run **ohpm cache clean** to clear the cache, then run **ohpm install** to install dependencies.
2. Check the **registry** configuration in the **.ohpmrc** file and ensure it is correct.
