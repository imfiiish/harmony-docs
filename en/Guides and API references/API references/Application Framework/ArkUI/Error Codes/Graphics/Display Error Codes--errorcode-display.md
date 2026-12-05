---
title: "Display Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-display
fileName: errorcode-display
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > Graphics"
updated: "2026-12-02 11:56:19"
---
# Display Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1400001 Invalid Display or Screen

**Error Message**

Invalid display or screen.

**Description**

This error code is reported when an invalid display, including a virtual screen, is operated.

**Possible Causes**

1. The virtual screen has not been created.
2. The virtual screen has been destroyed.

**Solution**

1. Before operating the virtual screen, check whether the virtual screen has been created.
2. Check whether the virtual screen has been destroyed.

#### 1400003 Abnormal Display Manager Service

**Error Message**

This display manager service works abnormally.

**Description**

This error code is reported when the display manager service is abnormal.

**Possible Causes**

1. The display manager service is not started normally.
2. The bottom-layer graphics synthesis and rendering are abnormal.

**Procedure**

System service error. Try again later or restart the device.

#### 1400004 Parameter Error

**Error Message**

Parameter error.

**Description**

This error code is reported when an input parameter is incorrect.

**Possible Causes**

The parameter value is out of range.

**Solution**

Correct the parameters.
