---
title: "ohos.screenLockFileManager Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-screenlockfilemanager
fileName: errorcode-screenlockfilemanager
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > Error Codes"
updated: "2026-12-02 11:55:38"
---
# ohos.screenLockFileManager Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 29300002 System Service Abnormal

**Error Message**

The system ability work abnormally.

**Possible Causes**

System services are not working properly. The possible causes are as follows:

1. Sensitive data access management on the lock screen is not started properly.
2. The read or write of IPC data fails.

**Solution**

System services do not work properly. Try again later or restart the device.

#### 29300003 Sensitive Data Access Management Under Lock Screen Is Not Enabled

**Error Message**

The application has not enabled the data protection under lock screen.

**Possible Causes**

1. The ohos.permission.PROTECT_SCREEN_LOCK_DATA permission is not configured through requestpermissions to enable sensitive data access management on the lock screen.
2. The device does not support sensitive data access management on the lock screen.

**Solution**

Configure the ohos.permission.PROTECT_SCREEN_LOCK_DATA permission through [requestpermissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#declaring-permissions-in-the-configuration-file) to enable sensitive data access management on the lock screen.

#### 29300004 Permission to Access Sensitive Data on the Lock Screen Has Been Revoked

**Error Message**

File access is denied.

**Possible Causes**

The permission to access sensitive data on the lock screen has been revoked.

**Solution**

Sensitive data cannot be accessed on the lock screen. If necessary, ask the user to unlock the screen again. The sensitive data can be used only after the screen is unlocked.

#### 29300005 Permission to Access Sensitive Data on the Lock Screen Is Not Requested

**Error Message**

File access was not acquired.

**Possible Causes**

The permission to access sensitive data on the lock screen is not requested.

**Solution**

Ensure that the permission to access sensitive data on the lock screen is requested before calling the API to revoke the permission.
