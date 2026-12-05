---
title: "User Status Awareness Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-userstatus
fileName: errorcode-userstatus
lang: en
section: "Guides and API references > API references > System > Hardware > Multimodal Awareness Kit > Error Codes"
updated: "2026-12-02 12:01:40"
---
# User Status Awareness Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 33900001 Service Exception

**Error Message**

Service exception. Possible causes:

1. System error, such as a null pointer and container-related exception.

2. Node-API invocation exception, such as invalid Node-API status.

**Description**

This error code is reported if a service exception occurs when the **on** or **off** API of the userStatus module is called.

**Possible Causes**

The service status is abnormal.

**Solution**

1. Retry the operation at a specified interval (for example, 1s) or at an exponential increase interval.
2. If the operation fails for three consecutive times, stop the retry. During this period, you can preferentially obtain the device list to check for device availability.

#### 33900002 Subscription Failed

**Error Message**

Subscription failed. Possible causes:

1. Callback registration failed.

2. Failed to bind the native object to the JS wrapper.

3. Node-API invocation exception, such as invalid Node-API status.

4. IPC request exception.

**Description**

This error code is reported if subscription fails when the **on** API of the userStatus module is called.

**Possible Causes**

Subscription to status change events has failed.

**Solution**

1. Retry the operation at a specified interval (for example, 1s) or at an exponential increase interval.
2. If the operation fails for three consecutive times, stop the retry.

#### 33500003 Unsubscription Failed

**Error Message**

Unsubscription failed. Possible causes:

1. Callback failure.

2. Node-API invocation exception, such as invalid Node-API status.

3. IPC request exception.

**Description**

This error code is reported if unsubscription fails when the **off** API of the userStatus module is called.

**Possible Causes**

Unsubscription from status change events has failed.

**Solution**

1. Retry the operation at a specified interval (for example, 1s) or at an exponential increase interval.
2. If the operation fails for three consecutive times, stop the retry.
