---
title: "CloudDisk_ResultList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-resultlist
fileName: capi-clouddisk-clouddisk-resultlist
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:57:57"
---
# CloudDisk_ResultList

```
typedef struct CloudDisk_ResultList {...} CloudDisk_ResultList
```

#### Overview

A struct that encapsulates the file sync result. It includes the absolute path of the file, sync result, and sync state or failure cause.

**Since**: 21

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header file**: [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [CloudDisk_PathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) pathInfo | Absolute path information of the file. |
| bool isSuccess{false} | Whether the operation is successful. The value **true** indicates the operation is successful; the value **false** (default) indicates the opposite. |
| [CloudDisk_SyncState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#clouddisk_syncstate) syncState | File sync state. It takes effect only when **isSuccess** is set to true. |
| [CloudDisk_ErrorReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#clouddisk_errorreason) errorReason | Reason why the file sync state fails to be obtained. It takes effect only when **isSuccess** is set to **false**. |
