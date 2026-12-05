---
title: "ohpm info Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-info-errorcode
fileName: ide-ohpm-info-errorcode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Error Codes"
updated: "2026-12-03 06:51:23"
---
# ohpm info Error Codes

#### 00639001 Failed to Obtain the Package

**Error Message**

Package Not Found Error.

**Symptom**

The package is not found.

**Possible Causes**

The package is not found in the central or private repository.

**Solution**

Check the package name and ensure that the package exists in the central or private repository.

#### 00639002 Empty Package Name

**Error Message**

Package Name Is Empty Error.

**Symptom**

The package name is empty.

**Possible Causes**

The package name is not configured when the command is executed.

**Solution**

Provide a valid package name.

#### 00639003 Unsupported Field Configured

**Error Message**

UnSupport Field Error.

**Symptom**

An unsupported value is specified for the **field** parameter.

**Possible Causes**

The command includes a field that is not supported.

**Solution**

Check and enter a supported value for the **field** parameter, such as **keywords**, **dependencies**, or **latest**.

#### 00639004 Invalid PageNum

**Error Message**

Invalid PageNum Error.

**Symptom**

The configured **PageNum** is invalid.

**Possible Causes**

The configured **PageNum** value is out of the valid range.

**Solution**

Set **PageNum** to a value within the valid range [1, 10000].

#### 00639005 Invalid PageSize

**Error Message**

Invalid PageSize Error.

**Symptom**

The configured **PageSize** is invalid.

**Possible Causes**

The configured **PageSize** value is out of the valid range.

**Solution**

Set **PageSize** to a value within the valid range [1, 500].
