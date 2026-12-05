---
title: "ohpm dist-tags Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-dist-tags-errorcode
fileName: ide-ohpm-dist-tags-errorcode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm > Error Codes"
updated: "2026-12-03 06:51:36"
---
# ohpm dist-tags Error Codes

#### 00623001 Invalid Tag

**Error Message**

Tag Invalid Error.

**Symptom**

The tag is invalid.

**Possible Causes**

The tag format does not meet the requirements.

**Solution**

Check the tag format and ensure it complies with the specifications. For details, see [ohpm dist-tags](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-dist-tags).

#### 00623003 Incorrect list Command

**Error Message**

List Command Param Error.

**Symptom**

Parameters for the **ohpm dist-tags list** command are incorrect.

**Possible Causes**

The **ohpm dist-tags list** command is incorrectly configured.

**Solution**

Ensure that the command follows the format **ohpm dist-tags list [<@group>/]<pkg>**.

#### 00623004 Incorrect Command Parameter Configuration

**Error Message**

SubCommand Param Error.

**Symptom**

Parameters for the subcommand are incorrect.

**Possible Causes**

The **<pkg>** and **<tag>** parameters are missing in the command.

**Solution**

Ensure that the command includes both the **<pkg>** and **<tag>** parameters.

#### 00623005 Publish Registry Address Not Configured

**Error Message**

Publish Registry Empty Error.

**Symptom**

The publish registry address is empty.

**Possible Causes**

The publish registry address is not set.

**Solution**

Run the **ohpm config set publish_registry <r>** command to set the publish registry address.

#### 00623006 Version Number Not Configured

**Error Message**

Version Empty Error.

**Symptom**

The version number is empty.

**Possible Causes**

The version number is not specified for the command.

**Solution**

Check and add the correct version number of the third-party library.

#### 00623007 No Subcommand Configured

**Error Message**

Subcommand Is Empty.

**Symptom**

The subcommand is empty.

**Possible Causes**

The **ohpm dist-tags** command does not contain a subcommand.

**Solution**

Configure a valid subcommand (such as **add**, **remove**, **update**, or **list**) for the **ohpm dist-tags** command.

#### 00623008 Unsupported Subcommand

**Error Message**

Subcommand Not Support.

**Symptom**

The subcommand is not supported.

**Possible Causes**

The subcommand is not supported.

**Solution**

Configure a valid subcommand (such as **add**, **remove**, **update**, or **list**) for the **ohpm dist-tags** command.
