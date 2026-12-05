---
title: "ohpm convert Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-convert-errorcode
fileName: ide-ohpm-convert-errorcode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Error Codes"
updated: "2026-12-03 06:51:36"
---
# ohpm convert Error Codes

#### 00636001 No Subdirectories

**Error Message**

No Subdirectories.

**Symptom**

No subdirectories are found.

**Possible Causes**

The local **node_modules** directory does not contain subdirectories.

**Solution**

Check the **node_modules** directory and ensure that valid subdirectories exist.

#### 00636002 artifactType Attribute Not Found

**Error Message**

Not Found Attribute Name.

**Symptom**

The **artifactType** attribute is not found.

**Possible Causes**

The **artifactType** attribute is not found in the **package.json** configuration file.

**Solution**

Ensure that the **artifactType** attribute exists in the **package.json** file.

#### 00636003 Invalid ruleType

**Error Message**

Invalid Rule Type.

**Symptom**

The rule type is invalid.

**Possible Causes**

**ruleType** corresponding to the **attrName** attribute is not found during configuration verification.

**Solution**

Ensure that **ruleType** exists in the configuration being verified.

#### 00636004 package.json File Not Found

**Error Message**

Not Found Constants.PackageJson.

**Symptom**

The **package.json** file is not found.

**Possible Causes**

The specified rule type does not exist in the configuration being verified.

**Solution**

Check the directory and ensure that the **package.json** file exists in the npm package.

#### 00636005 Failed to Convert the Package

**Error Message**

Convert Package Failed.

**Symptom**

Failed to convert the package.

**Possible Causes**

Required fields are missing in the **package.json** configuration file of the npm package.

**Solution**

Check the **package.json** file in the npm package to ensure that all required fields exist and their values comply with the specified requirements. For details about the fields, see [oh-package.json5](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-oh-package-json5).

#### 00636006 Incorrect node_modules Directory Configuration

**Error Message**

Configure Node Modules Error.

**Symptom**

The **node_modules** directory is incorrectly configured.

**Possible Causes**

The **node_modules** directory is incorrectly configured for conversion in local mode.

**Solution**

Configure the correct **node_modules** directory to ensure successful conversion.
