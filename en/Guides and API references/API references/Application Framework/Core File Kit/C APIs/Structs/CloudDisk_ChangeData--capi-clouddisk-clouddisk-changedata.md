---
title: "CloudDisk_ChangeData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-changedata
fileName: capi-clouddisk-clouddisk-changedata
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:56:55"
---
# CloudDisk_ChangeData

```
typedef struct CloudDisk_ChangeData  {...} CloudDisk_ChangeData
```

#### Overview

A struct that encapsulates the event data generated when a single file under the sync root path is changed. It includes the file's unique ID, the parent directory's unique ID, relative path, change type, file size, and timestamp.

**Since**: 21

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header file**: [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t updateSequenceNumber{0} | Update sequence number of the change event. It is incremented by 1 monotonically each time a file is changed, and is used for incremental change query. Value range: [0, 2^64 – 1] |
| CloudDisk_FileIdInfo fileId | Globally unique file ID. It remains unchanged within the lifecycle of the file. |
| CloudDisk_FileIdInfo parentFileId | Unique ID of the parent directory to which the file or directory belongs. |
| [CloudDisk_PathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) relativePathInfo | Relative path of the file under the sync root path. |
| [CloudDisk_OperationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h#clouddisk_operationtype) operationType | Change operation type of the file (for example, create, delete, and move). |
| uint64_t size{0} | File size, in bytes. |
| uint64_t mtime{0} | File modification time, in milliseconds. |
| uint64_t timeStamp{0} | Time when a change event occurs, in milliseconds. |
