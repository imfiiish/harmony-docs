---
title: "Sideloading (Sideloading Security Control)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-devicesecurity-sideloading
fileName: errorcode-devicesecurity-sideloading
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > ArkTS APIs > ArkTS API Error Codes"
updated: "2026-12-02 12:02:41"
---
# Sideloading (Sideloading Security Control)

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1006205000 Internal Error

**Error Message**

Internal error. Possible causes: 1.System is busy or resources are insufficient; 2.Abnormal system environment. Please try again later, you can check the logs for more information.

**Error Description**

An internal error occurred during sideloading security control.

**Possible Causes**

1. The system is busy or resources are insufficient.
2. The system environment is abnormal.

**Solution**

Try again later. If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1006205001 Invalid Parameter

**Error Message**

Invalid parameter.

**Error Description**

Invalid parameter.

**Possible Causes**

1. The value of a mandatory parameter is null or undefined.
2. Ensure that the original context of the app is used.

**Solution**

Check the input **context** parameter and ensure that the original context of the app is used.

#### 1006205002 Sideloading Security Control Not Supported

**Error Message**

Sideloading is not supported.

**Error Description**

The current device or system does not support sideloading security control.

**Possible Causes**

1. The device type does not support the sideloading function.
2. The tablet is in tablet mode.

**Solution**

Check whether the current device or system version supports sideloading security control.
