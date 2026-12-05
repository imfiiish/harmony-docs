---
title: "ohpm unpublish Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-unpublish-errorcode
fileName: ide-ohpm-unpublish-errorcode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Error Codes"
updated: "2026-12-03 06:51:33"
---
# ohpm unpublish Error Codes

#### 00610001 Version Not Specified and Force Flag Missing for ohpm unpublish

**Error Message**

Delete All Version Pkg Not Force.

**Symptom**

Failed to unpublish all versions of a package without using the force (**-f**) flag.

**Possible Causes**

The **ohpm unpublish pkg** command is executed with neither a specified version number of the third-party library nor the **--force** flag.

**Solution**

If no version is specified, append the **--force** flag to unpublish all versions of the third-party library.
