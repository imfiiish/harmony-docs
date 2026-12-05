---
title: "CloudDisk_FailedList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-failedlist
fileName: capi-clouddisk-clouddisk-failedlist
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:57:40"
---
# CloudDisk_FailedList

```
typedef struct CloudDisk_FailedList {...} CloudDisk_FailedList
```

#### Overview

A struct that encapsulates the list of files that failed to synchronize. It includes the file path information and the specific failure cause.

**Since**: 21

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header file**: [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [CloudDisk_PathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) pathInfo | Absolute path information of the file that failed to synchronize. |
| [CloudDisk_ErrorReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#clouddisk_errorreason) errorReason | Reason why the file fails to be synchronized. |
