---
title: "ohpm list Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-list-errorcode
fileName: ide-ohpm-list-errorcode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Error Codes"
updated: "2026-12-03 06:51:27"
---
# ohpm list Error Codes

#### 00622014 parameterFile Configuration Error

**Error Message**

Parameter File Not Config Error.

**Symptom**

**parameterFile** is not configured.

**Possible Causes**

The **parameterFile** configuration is incorrect.

**Solution**

Ensure that the **parameterFile** configuration is correct. For modification details, see [parameterFile](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-oh-package-json5#section122411462820).

#### 00608001 Package Not Found

**Error Message**

Pkg Not Found.

**Symptom**

The package is not found.

**Possible Causes**

The **oh-package.json5** file does not exist in the directory.

**Solution**

Ensure that the **oh-package.json5** file exists in the current directory.

#### 00618005 Circular Dependency Detected

**Error Message**

Invalid Dependency.

**Symptom**

An invalid dependency exists.

**Possible Causes**

A circular dependency exists, for example, **ma@1.0.0** -> **mb@1.0.0** -> **mc@1.0.0** -> **ma@1.0.0**.

**Solution**

Check the dependency configuration and ensure that there are no circular dependencies.
