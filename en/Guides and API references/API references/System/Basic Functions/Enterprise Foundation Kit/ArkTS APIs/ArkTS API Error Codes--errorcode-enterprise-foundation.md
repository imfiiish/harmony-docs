---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-foundation
fileName: errorcode-enterprise-foundation
lang: en
section: "Guides and API references > API references > System > Basic Functions > Enterprise Foundation Kit > ArkTS APIs"
updated: "2026-12-02 12:01:07"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal). If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1029200001 Batch Enterprise Data Deployment and Restoration Service Not Started

**Message**

The enterprise batch deploy restore service is not started.

**Description**

The batch enterprise data deployment and restoration service is not started.

**Possible causes**

The batch enterprise data deployment and restoration service is not enabled.

**Solution**

Before using the batch enterprise data deployment and restoration service, you need to enable it on the HUAWEI Enterprise Manager (HEM) platform. For details, please refer to the instructions on how to manage deployment policies.

#### 1029200002 Batch Enterprise Data Deployment and Restoration Service Busy

**Message**

The enterprise batch deploy restore service is busy.

**Description**

The batch enterprise data deployment and restoration service is busy.

**Possible causes**

A backup or restoration task is in progress.

**Solution**

1. Wait until the current task is complete.
2. Manually cancel the current task.

#### 1029200003 No Backup or Restoration Task in Progress

**Message**

No backup or restore task in progress.

**Description**

No backup or restoration task is in progress.

**Possible causes**

No backup or restoration task is in progress.

**Solution**

Check whether any backup or restoration task is in progress.

#### 1029200004 Backup or Restoration Operation Canceled by User

**Message**

The backup or restore operation was canceled by the user.

**Description**

The user cancels the backup or restoration operation.

**Possible causes**

The backup or restoration task has been canceled by the user.

**Solution**

Check whether the backup or restoration operation is canceled.

#### 1029200005 Directory Does Not Exist

**Message**

No such directory.

**Description**

The directory does not exist.

**Possible causes**

The specified directory does not exist.

**Solution**

Ensure that the parameters are set correctly.

#### 1029200006 Not a Directory

**Message**

Not a directory.

**Description**

The specified directory is invalid.

**Possible causes**

The specified directory is invalid.

**Solution**

Ensure that the parameters are set correctly.

#### 1029200007 Batch Enterprise Data Deployment and Restoration Service Error

**Message**

The enterprise batch deploy restore service is abnormal.Possible causes: File operation exception.

**Description**

The batch enterprise data deployment and restoration service is abnormal. This may be caused by an abnormal file operation.

**Possible causes**

The system service is abnormal.

**Solution**

If a system service exception occurs, try again and [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/) if necessary.
