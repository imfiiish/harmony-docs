---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection
fileName: errorcode-enterprise-threat-protection
lang: en
section: "Guides and API references > API references > System > Security > Enterprise Threat Protection Kit > ArkTS API"
updated: "2026-12-02 12:01:02"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal). If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1023801001 System Internal Error

**Error Message**

System service exception.

**Error Description**

A system internal error has occurred.

**Possible Causes**

The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure.

**Solution**

1. Ensure that the system status is normal and try again.
2. If the fault persists, submit a ticket online.

#### 1023802001 Target File Not Exist

**Error Message**

File not found.

**Error Description**

The file in does not exist in the target path.

**Possible Causes**

The target path is incorrectly configured or the file has been deleted.

**Solution**

Verify the target path and file status.

#### 1023802002 Path Cannot Be Accessed or Handled

**Error Message**

Access and disposal denied for this path.

**Error Description**

The target path cannot be accessed or handled.

**Possible Causes**

The target path does not meet the [file access restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-introduction#file-access-restrictions) or [file handling restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-introduction#file-handling-restrictions), such as permission levels and app sandbox restrictions.

**Solution**

Check whether the path meets the access and handling restrictions.

#### 1023802003 File Name Conflict

**Error Message**

A file with the same name already exists in the restored path.

**Error Description**

Duplicate file names exist in the restoration path.

**Possible Causes**

The restoration fails because new and old files have the same name.

**Solution**

Check whether duplicate file names exist in the restoration path. You can rename the files or delete the old files to rectify the fault.

#### 1023803001 Attempting to Access Files of Other Users

**Error Message**

Access to other users' files is restricted.

**Error Description**

The target path contains files of other users.

**Possible Causes**

The file resources are not under the current user account.

**Solution**

Verify the identity of the current user and change the path to a valid one.

#### 1023804001 Invalid File Type

**Error Message**

Invalid file type.

**Error Description**

The file type in the target path is invalid.

**Possible Causes**

Currently, only single files can be handled. Directories are not supported.

**Solution**

Check whether the path contains a single file. If not, change the target to a single file and perform the operation again.

#### 1023804002 Handling Not Supported

**Error Message**

Disposal is not supported. Please handle it manually.

**Error Description**

The target path cannot be handled.

**Possible Causes**

The target path is the app package path. You are advised to handle it in the following ways:

1. Prohibit the app from running.
2. Uninstall the app.

**Solution**

Check whether the path is the app package path and select a proper handling method. For details about the handling methods, see [file access restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-introduction#file-access-restrictions) and [file handling restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-introduction#file-handling-restrictions).

#### 1023804003 Invalid Operation

**Error Message**

Invalid operation.

**Error Description**

The requested isolation ID is invalid.

**Possible Causes**

The requested ID is in an incorrect format or is invalid.

**Solution**

Check whether the isolation ID is the same as that stored in the app and whether the file corresponding to the isolation ID is in the isolated state (that is, there is an isolation record that has not been released).

#### 1023805001 Insufficient Space in Isolation Zone

**Error Message**

Quarantine storage space is full.

**Error Description**

The space in the isolation zone is insufficient.

**Possible Causes**

The disk in the isolation zone is full or has reached the upper capacity limit.

**Solution**

1. Check the space usage and status of the current isolation zone.
2. Use the removeIsolatedFile API to clear the space of the isolation area.

#### 1023806001 Database Corrupted

**Error Message**

Database corruption detected.

**Error Description**

The database is corrupted.

**Possible Causes**

The table structure is abnormal or the connection fails.

**Solution**

1. Run preliminary self-check commands or view logs to obtain detailed error information.
2. If the fault persists, submit a ticket online.

#### 1023807001 Process Not Exist

**Error Message**

Process not found.

**Error Description**

The process to be handled does not exist or has stopped running.

**Possible Causes**

The process ID is incorrect or the process has exited.

**Solution**

Ensure that the input process ID is correct. You are advised to use the task manager or other tools to verify the actual PID of the target process.

#### 1023807002 System Processes Cannot Be Handled

**Error Message**

Access and disposal are denied for this process.

**Error Description**

The target process is a key system process and cannot be handled.

**Possible Causes**

The process is a system process and cannot be handled.

**Solution**

If the target process is not a system process, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/).

#### 1023807003 Other User's Process Cannot Be Handled

**Error Message**

Access to other users' processes is not allowed.

**Error Description**

The target process belongs to another user, and the current user does not have the permission to handle the process.

**Possible Causes**

The target process is started by another user.

**Solution**

Check whether the target process ID belongs to the current user.
